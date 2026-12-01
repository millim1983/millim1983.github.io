import numpy as np
from scipy import stats
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, roc_auc_score, average_precision_score, precision_score, recall_score, confusion_matrix

def wilson(k, n, conf=0.95):
    z = stats.norm.ppf(1 - (1 - conf) / 2)
    p = k / n
    den = 1 + z**2 / n
    c = (p + z**2 / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / den
    return c - h, c + h

# 1) Wilson interval width for observed accuracy 95% at various n
print("n, wilson95 (acc=0.95), width, wald")
for n in [100, 400, 1000, 4000, 10000]:
    k = int(round(0.95 * n))
    lo, hi = wilson(k, n)
    ci = stats.binomtest(k, n).proportion_ci(confidence_level=0.95, method="wilson")
    se = np.sqrt(0.95 * 0.05 / n)
    print(n, f"[{lo:.4f}, {hi:.4f}]", f"width={hi-lo:.4f}", f"scipy=[{ci.low:.4f}, {ci.high:.4f}]", f"wald=[{0.95-1.96*se:.4f}, {0.95+1.96*se:.4f}]")

# 2) imbalanced classification
X, y = make_classification(n_samples=20000, n_features=20, n_informative=5,
                           weights=[0.99, 0.01], flip_y=0.0, class_sep=2.0, random_state=42)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.5, stratify=y, random_state=42)
clf = LogisticRegression(max_iter=1000).fit(Xtr, ytr)
s = clf.predict_proba(Xte)[:, 1]
pred = (s >= 0.5).astype(int)
tn, fp, fn, tp = confusion_matrix(yte, pred).ravel()
print("test n", len(yte), "positives", yte.sum())
print("TN FP FN TP", tn, fp, fn, tp)
print("all-negative accuracy", accuracy_score(yte, np.zeros_like(yte)))
print("accuracy", accuracy_score(yte, pred))
print("precision", precision_score(yte, pred, zero_division=0), "recall", recall_score(yte, pred))
print("ROC-AUC", roc_auc_score(yte, s), "AP", average_precision_score(yte, s))
print("recall wilson", wilson(tp, tp + fn), "precision wilson", wilson(tp, tp + fp) if tp+fp>0 else None)
print("accuracy wilson", wilson(tn + tp, len(yte)))

# 3) bootstrap CI (percentile), B=2000, stratified not used
rng = np.random.default_rng(0)
B = 2000
aucs, aps = [], []
n = len(yte)
for _ in range(B):
    idx = rng.integers(0, n, n)
    if yte[idx].sum() == 0:
        continue
    aucs.append(roc_auc_score(yte[idx], s[idx]))
    aps.append(average_precision_score(yte[idx], s[idx]))
print("boot ROC-AUC 95%", np.percentile(aucs, [2.5, 97.5]))
print("boot AP 95%", np.percentile(aps, [2.5, 97.5]))
