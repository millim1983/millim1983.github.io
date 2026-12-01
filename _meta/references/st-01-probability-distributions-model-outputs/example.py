import numpy as np
from scipy.special import softmax, log_softmax, expit
from scipy.optimize import minimize_scalar

# 1) softmax with temperature on a fixed logit vector
z = np.array([2.0, 1.0, 0.1])
for T in [0.5, 1.0, 2.0, 5.0]:
    p = softmax(z / T)
    print(f"T={T}", np.round(p, 4), "entropy", round(float(-(p*np.log(p)).sum()), 4))
print("sigmoid(2.0)", round(float(expit(2.0)), 4), "softmax([2,0])", np.round(softmax(np.array([2.0, 0.0])), 4))

# 2) simulated overconfident model
rng = np.random.default_rng(0)
K, n = 10, 20000
true_logits = rng.normal(0, 1.5, size=(n, K))
true_p = softmax(true_logits, axis=1)
y = np.array([rng.choice(K, p=pp) for pp in true_p])
model_logits = 2.5 * true_logits  # overconfident by factor 2.5
val, test = slice(0, 10000), slice(10000, n)

def ece(logits, y, M=15):
    p = softmax(logits, axis=1)
    conf = p.max(1); pred = p.argmax(1); acc = (pred == y)
    bins = np.linspace(0, 1, M + 1)
    e = 0.0
    for lo, hi in zip(bins[:-1], bins[1:]):
        m = (conf > lo) & (conf <= hi)
        if m.any():
            e += m.mean() * abs(acc[m].mean() - conf[m].mean())
    return e, acc.mean(), conf.mean()

def nll(T, logits, y):
    return -log_softmax(logits / T, axis=1)[np.arange(len(y)), y].mean()

res = minimize_scalar(nll, bounds=(0.05, 20), method="bounded", args=(model_logits[val], y[val]))
T = res.x
print("fitted T", round(T, 3))
e0, a0, c0 = ece(model_logits[test], y[test])
e1, a1, c1 = ece(model_logits[test] / T, y[test])
print(f"before: ECE={e0:.4f} acc={a0:.4f} meanconf={c0:.4f} NLL={nll(1.0, model_logits[test], y[test]):.4f}")
print(f"after : ECE={e1:.4f} acc={a1:.4f} meanconf={c1:.4f} NLL={nll(T, model_logits[test], y[test]):.4f}")
