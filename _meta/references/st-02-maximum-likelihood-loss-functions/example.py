import numpy as np

# 1) gradient w.r.t. logit z for one sample with y=1
def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))

for z in [-6.0, -2.0, 0.0, 2.0]:
    p = sigmoid(z)
    g_ce = p - 1.0                    # d/dz of -log p
    g_mse = (p - 1.0) * p * (1 - p)   # d/dz of 0.5*(p-1)^2
    print(f"z={z:+.0f} p={p:.4f} dCE/dz={g_ce:+.4f} dMSE/dz={g_mse:+.4f}")

# 2) logistic regression trained by gradient descent with CE vs MSE
rng = np.random.default_rng(0)
n = 1000
X = rng.normal(size=(n, 2))
w_true = np.array([2.0, -1.0])
y = (rng.random(n) < sigmoid(X @ w_true)).astype(float)
Xb = np.hstack([X, np.ones((n, 1))])

def train(loss, w0, lr=0.5, steps=200):
    w = w0.copy()
    norms = []
    for t in range(steps):
        p = sigmoid(Xb @ w)
        if loss == "ce":
            g = Xb.T @ (p - y) / n
        else:
            g = Xb.T @ ((p - y) * p * (1 - p)) / n
        norms.append(np.linalg.norm(g))
        w -= lr * g
    p = sigmoid(Xb @ w)
    acc = ((p >= 0.5) == y).mean()
    nll = -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))
    return w, norms, acc, nll

w0 = np.array([-4.0, 4.0, 0.0])  # badly wrong start
for steps in [200, 2000]:
    for loss in ["ce", "mse"]:
        w, norms, acc, nll = train(loss, w0, steps=steps)
        print(f"{loss} steps={steps}: |grad| step0={norms[0]:.4f} step50={norms[50]:.4f} "
              f"w={np.round(w, 3)} acc={acc:.3f} NLL={nll:.4f}")

# 3) constant fit: MSE -> mean, MAE -> median (data with one outlier)
d = np.array([1.0, 2.0, 2.5, 3.0, 3.5, 4.0, 30.0])
c = np.linspace(0, 35, 350001)
mse_c = c[np.argmin(((d[:, None] - c) ** 2).mean(0))]
mae_c = c[np.argmin(np.abs(d[:, None] - c).mean(0))]
print("mean", round(d.mean(), 4), "MSE argmin", round(mse_c, 4))
print("median", np.median(d), "MAE argmin", round(mae_c, 4))

# 4) focal loss vs CE ratio (gamma=2)
for pt in [0.5, 0.9, 0.968]:
    ce = -np.log(pt)
    fl = (1 - pt) ** 2 * ce
    print(f"pt={pt} CE={ce:.4f} FL={fl:.6f} CE/FL={ce/fl:.1f}")

# 5) ridge solution equals MAP with Gaussian prior (lambda = sigma^2/tau^2)
from scipy.optimize import minimize
Xr = rng.normal(size=(50, 3))
yr = Xr @ np.array([1.0, 0.5, -2.0]) + rng.normal(0, 1.0, 50)
sigma2, tau2 = 1.0, 0.25
lam = sigma2 / tau2
w_ridge = np.linalg.solve(Xr.T @ Xr + lam * np.eye(3), Xr.T @ yr)
neglogpost = lambda w: ((yr - Xr @ w) ** 2).sum() / (2 * sigma2) + (w ** 2).sum() / (2 * tau2)
w_map = minimize(neglogpost, np.zeros(3)).x
w_ols = np.linalg.lstsq(Xr, yr, rcond=None)[0]
print("OLS  ", np.round(w_ols, 4))
print("ridge", np.round(w_ridge, 4))
print("MAP  ", np.round(w_map, 4))
