"""st-04 예제: 같은 검사셋에서 분류기 비교 (McNemar, 짝지은 부트스트랩, 5x2cv, 다중 비교, Friedman).

실행: python -X utf8 example.py > output.txt
환경: Python 3.14, NumPy 2.3.5, SciPy 1.17.1, scikit-learn 1.8.0, statsmodels 0.15.0
"""
import itertools
import numpy as np
from scipy import stats
from sklearn.base import clone
from sklearn.datasets import make_classification
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from statsmodels.stats.contingency_tables import mcnemar
from statsmodels.stats.multitest import multipletests


def classifiers():
    return {
        "LR": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
        "NB": GaussianNB(),
        "KNN": make_pipeline(StandardScaler(), KNeighborsClassifier(15)),
        "DT": DecisionTreeClassifier(max_depth=5, random_state=0),
        "GB": GradientBoostingClassifier(random_state=0),
        "RF": RandomForestClassifier(200, random_state=0),
    }


def table(ca, cb):
    """Dietterich(1998) 표기. n01: A만 틀림, n10: B만 틀림."""
    n00 = int(np.sum(~ca & ~cb)); n01 = int(np.sum(~ca & cb))
    n10 = int(np.sum(ca & ~cb)); n11 = int(np.sum(ca & cb))
    return n00, n01, n10, n11


def mcnemar_all(ca, cb):
    n00, n01, n10, n11 = table(ca, cb)
    t = [[n00, n01], [n10, n11]]
    return (n00, n01, n10, n11,
            mcnemar(t, exact=True).pvalue,
            mcnemar(t, exact=False, correction=True),
            mcnemar(t, exact=False, correction=False))


def diff_stat(a, b, axis=-1):
    return b.mean(axis=axis) - a.mean(axis=axis)


# ---------- 1. 데이터와 분류기 ----------
X, y = make_classification(n_samples=23000, n_features=20, n_informative=6, n_redundant=2,
                           n_clusters_per_class=2, class_sep=0.8, flip_y=0.03, random_state=42)
Xtr, ytr, Xpool, ypool = X[:3000], y[:3000], X[3000:], y[3000:]
correct = {}
for name, m in classifiers().items():
    correct[name] = m.fit(Xtr, ytr).predict(Xpool) == ypool
N_MAIN = 2000
print("[1] accuracy on test set (first 2000 of pool) / full pool 20000")
for name, c in correct.items():
    print(f"  {name:3s} acc2000={c[:N_MAIN].mean():.4f} acc20000={c.mean():.4f}")

# ---------- 2. McNemar: A=GB, B=RF ----------
ca, cb = correct["GB"][:N_MAIN], correct["RF"][:N_MAIN]
n00, n01, n10, n11, p_exact, r_cc, r_nc = mcnemar_all(ca, cb)
print("\n[2] McNemar, A=GB, B=RF, n=2000")
print(f"  n00={n00} n01={n01} n10={n10} n11={n11}  discordant={n01 + n10}")
print(f"  acc_A={ca.mean():.4f} acc_B={cb.mean():.4f} diff(B-A)={(n01 - n10) / N_MAIN:.4f}")
print(f"  exact binomial     p={p_exact:.4f}  (scipy binomtest p={stats.binomtest(min(n01, n10), n01 + n10, 0.5).pvalue:.4f})")
print(f"  chi2 corrected     stat={r_cc.statistic:.4f} p={r_cc.pvalue:.4f}  (manual stat={(abs(n01 - n10) - 1) ** 2 / (n01 + n10):.4f})")
print(f"  chi2 uncorrected   stat={r_nc.statistic:.4f} p={r_nc.pvalue:.4f}")

# ---------- 3. 표준오차: 독립 가정 vs 짝지은 구조 ----------
pa, pb = 1 - ca.mean(), 1 - cb.mean()
se_indep = np.sqrt(pa * (1 - pa) / N_MAIN + pb * (1 - pb) / N_MAIN)
d = cb.astype(float) - ca.astype(float)
se_pair = d.std(ddof=1) / np.sqrt(N_MAIN)
print("\n[3] standard error of diff(B-A)")
print(f"  independent-samples formula se={se_indep:.5f}")
print(f"  paired (per-example difference) se={se_pair:.5f}  ratio={se_indep / se_pair:.2f}")
print(f"  agreement rate={(n00 + n11) / N_MAIN:.4f}")

# ---------- 4. 짝지은 부트스트랩 ----------
print("\n[4] bootstrap 95% CI of diff(B-A), n_resamples=9999")
for paired in (True, False):
    for method in ("percentile", "BCa"):
        res = stats.bootstrap((ca.astype(float), cb.astype(float)), diff_stat, paired=paired,
                              vectorized=True, n_resamples=9999, confidence_level=0.95,
                              method=method, rng=np.random.default_rng(0))
        ci = res.confidence_interval
        print(f"  paired={str(paired):5s} {method:10s} [{ci.low:.4f}, {ci.high:.4f}] "
              f"width={ci.high - ci.low:.4f} boot_se={res.standard_error:.5f}")

# ---------- 5. 검사셋 크기와 p값 ----------
print("\n[5] test-set size vs p-value (first n of pool)")
for a, b in (("GB", "RF"), ("KNN", "DT")):
    for n in (500, 2000, 20000):
        xa, xb = correct[a][:n], correct[b][:n]
        _, m01, m10, _, pe, _, _ = mcnemar_all(xa, xb)
        res = stats.bootstrap((xa.astype(float), xb.astype(float)), diff_stat, paired=True,
                              vectorized=True, n_resamples=9999, method="percentile",
                              rng=np.random.default_rng(0))
        ci = res.confidence_interval
        print(f"  A={a:3s} B={b:3s} n={n:5d} n01={m01:4d} n10={m10:4d} diff={(m01 - m10) / n:+.4f} "
              f"CI=[{ci.low:+.4f}, {ci.high:+.4f}] exact_p={pe:.3g}")

# ---------- 6. 5x2cv paired t (Dietterich 1998), A=GB, B=RF, S=학습 3000건 ----------
print("\n[6] 5x2cv paired t on S (3000 examples), A=GB, B=RF, df=5")
base = classifiers()
for seed in range(5):
    s2, p11 = [], None
    for rep in range(5):
        skf = StratifiedKFold(2, shuffle=True, random_state=seed * 100 + rep)
        ps = []
        for tr, te in skf.split(Xtr, ytr):
            ea = 1 - clone(base["GB"]).fit(Xtr[tr], ytr[tr]).score(Xtr[te], ytr[te])
            eb = 1 - clone(base["RF"]).fit(Xtr[tr], ytr[tr]).score(Xtr[te], ytr[te])
            ps.append(ea - eb)
        if p11 is None:
            p11 = ps[0]
        pbar = (ps[0] + ps[1]) / 2
        s2.append((ps[0] - pbar) ** 2 + (ps[1] - pbar) ** 2)
    t = p11 / np.sqrt(np.mean(s2))
    print(f"  seed={seed} p1(1)={p11:+.4f} t={t:+.3f} p={2 * stats.t.sf(abs(t), 5):.4f}")

# ---------- 7. 다중 비교: 6개 분류기의 15쌍, n=500 ----------
print("\n[7] all 15 pairs, exact McNemar, n=500, alpha=0.05")
names = list(correct)
pairs = list(itertools.combinations(names, 2))
pvals = np.array([mcnemar_all(correct[a][:500], correct[b][:500])[4] for a, b in pairs])
rej_b, adj_b, _, _ = multipletests(pvals, alpha=0.05, method="bonferroni")
rej_h, adj_h, _, _ = multipletests(pvals, alpha=0.05, method="holm")
for i in np.argsort(pvals):
    a, b = pairs[i]
    print(f"  {a:3s}-{b:3s} raw={pvals[i]:.3g} bonf={adj_b[i]:.3g} holm={adj_h[i]:.3g} "
          f"reject raw/bonf/holm={int(pvals[i] < 0.05)}/{int(rej_b[i])}/{int(rej_h[i])}")
print(f"  rejected: raw={int(np.sum(pvals < 0.05))} bonferroni={int(rej_b.sum())} holm={int(rej_h.sum())}")

# ---------- 8. 귀무가설이 참일 때 15번 검정 ----------
print("\n[8] null simulation: 15 independent exact tests per family, 2000 families")
rng = np.random.default_rng(1)
any_raw = any_bonf = any_holm = 0
n_reject = n_tests = 0
for _ in range(2000):
    nd = rng.binomial(500, 0.2, size=15)            # 불일치 쌍 수
    k = rng.binomial(nd, 0.5)                        # 귀무가설: n01 ~ Bin(nd, 0.5)
    pv = np.array([stats.binomtest(int(ki), int(ni), 0.5).pvalue for ki, ni in zip(k, nd)])
    any_raw += np.any(pv < 0.05)
    n_reject += int(np.sum(pv < 0.05)); n_tests += pv.size
    any_bonf += multipletests(pv, 0.05, "bonferroni")[0].any()
    any_holm += multipletests(pv, 0.05, "holm")[0].any()
print(f"  P(at least one rejection): raw={any_raw / 2000:.3f} bonferroni={any_bonf / 2000:.3f} holm={any_holm / 2000:.3f}")
r = n_reject / n_tests
print(f"  per-test rejection rate={r:.4f} ({n_reject}/{n_tests})  1-(1-rate)^15={1 - (1 - r) ** 15:.3f}")
print(f"  1-(1-0.05)^15={1 - 0.95 ** 15:.3f}")

# ---------- 9. 여러 데이터셋: Friedman + Nemenyi (Demsar 2006) ----------
print("\n[9] Friedman over 14 synthetic data sets, 6 classifiers")
rng = np.random.default_rng(7)
acc = []
for i in range(14):
    Xi, yi = make_classification(n_samples=3000, n_features=20,
                                 n_informative=int(rng.integers(3, 11)), n_redundant=2,
                                 n_clusters_per_class=int(rng.integers(1, 4)),
                                 class_sep=float(rng.uniform(0.5, 1.5)),
                                 flip_y=float(rng.uniform(0.0, 0.1)), random_state=100 + i)
    acc.append([m.fit(Xi[:1000], yi[:1000]).score(Xi[1000:], yi[1000:]) for m in classifiers().values()])
acc = np.array(acc)
ranks = stats.rankdata(-acc, axis=1)
R = ranks.mean(0)
N, k = acc.shape
chi2 = 12 * N / (k * (k + 1)) * (np.sum(R ** 2) - k * (k + 1) ** 2 / 4)
ff = (N - 1) * chi2 / (N * (k - 1) - chi2)
fr = stats.friedmanchisquare(*acc.T)
print("  mean acc  " + " ".join(f"{n}={v:.4f}" for n, v in zip(names, acc.mean(0))))
print("  avg rank  " + " ".join(f"{n}={v:.3f}" for n, v in zip(names, R)))
print(f"  chi2_F={chi2:.3f} (scipy {fr.statistic:.3f}, p={fr.pvalue:.3g})  F_F={ff:.3f} "
      f"p={stats.f.sf(ff, k - 1, (k - 1) * (N - 1)):.3g} df=({k - 1},{(k - 1) * (N - 1)})")
cd = 2.850 * np.sqrt(k * (k + 1) / (6 * N))        # q_0.05, k=6: Demsar(2006) Table 5(a)
print(f"  Nemenyi CD(alpha=0.05)={cd:.3f}")
order = np.argsort(R)
for i, j in itertools.combinations(order, 2):
    if abs(R[i] - R[j]) >= cd:
        print(f"  differ: {names[i]} vs {names[j]} (rank diff {abs(R[i] - R[j]):.3f})")
