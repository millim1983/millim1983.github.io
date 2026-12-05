import numpy as np
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import KFold, cross_val_score

f = lambda x: np.sin(2 * np.pi * x)
SIGMA = 0.3          # noise std -> irreducible error 0.09
N_TRAIN = 30
R = 500              # number of simulated training sets
x_test = np.linspace(0.05, 0.95, 50)

def make_data(rng, n):
    x = rng.uniform(0, 1, n)
    return x, f(x) + rng.normal(0, SIGMA, n)

def poly(deg, reg=None, alpha=0.0):
    steps = [PolynomialFeatures(deg, include_bias=False), StandardScaler()]
    if reg is None:
        steps.append(LinearRegression())
    elif reg == "ridge":
        steps.append(Ridge(alpha=alpha))
    else:
        steps.append(Lasso(alpha=alpha, max_iter=200000))
    return make_pipeline(*steps)

def bias_variance(model_fn, seed=0):
    rng = np.random.default_rng(seed)
    preds = np.empty((R, len(x_test)))
    test_mse = np.empty(R)
    for r in range(R):
        x, y = make_data(rng, N_TRAIN)
        m = model_fn().fit(x[:, None], y)
        preds[r] = m.predict(x_test[:, None])
        y_new = f(x_test) + rng.normal(0, SIGMA, len(x_test))
        test_mse[r] = np.mean((y_new - preds[r]) ** 2)
    bias2 = np.mean((preds.mean(0) - f(x_test)) ** 2)
    var = np.mean(preds.var(0))
    return bias2, var, test_mse.mean()

print("== polynomial degree (OLS) ==")
for d in [1, 3, 5, 9, 12]:
    b, v, e = bias_variance(lambda: poly(d))
    print(f"deg={d:2d} bias2={b:.4f} var={v:.4f} sum+noise={b+v+SIGMA**2:.4f} empirical={e:.4f}")

print("== ridge, degree 12 ==")
for a in [1e-4, 1e-2, 1e-1, 1.0, 10.0]:
    b, v, e = bias_variance(lambda: poly(12, "ridge", a))
    print(f"alpha={a:g} bias2={b:.4f} var={v:.4f} sum+noise={b+v+SIGMA**2:.4f} empirical={e:.4f}")

print("== lasso, degree 12: nonzero coefficients ==")
rng = np.random.default_rng(1)
x, y = make_data(rng, N_TRAIN)
for a in [1e-3, 1e-2, 1e-1]:
    m = poly(12, "lasso", a).fit(x[:, None], y)
    coef = m[-1].coef_
    print(f"alpha={a:g} nonzero={np.sum(np.abs(coef) > 1e-8)}/12")
m = poly(12, "ridge", 1e-2).fit(x[:, None], y)
print(f"ridge alpha=0.01 nonzero={np.sum(np.abs(m[-1].coef_) > 1e-8)}/12")

print("== 10-fold CV on one training set vs true test error ==")
rng = np.random.default_rng(2)
x, y = make_data(rng, N_TRAIN)
xt = rng.uniform(0, 1, 100000)
yt = f(xt) + rng.normal(0, SIGMA, xt.size)
for d in [1, 3, 5, 9, 12]:
    m = poly(d)
    cv = -cross_val_score(m, x[:, None], y, cv=KFold(10, shuffle=True, random_state=0),
                          scoring="neg_mean_squared_error")
    true_err = np.mean((yt - m.fit(x[:, None], y).predict(xt[:, None])) ** 2)
    print(f"deg={d:2d} CV10={cv.mean():.4f} (fold sd {cv.std(ddof=1):.4f}) true={true_err:.4f}")

cv12 = -cross_val_score(poly(12), x[:, None], y, cv=KFold(10, shuffle=True, random_state=0),
                        scoring="neg_mean_squared_error")
print("deg=12 fold errors (sorted):", np.round(np.sort(cv12), 2))

print("== variability of CV estimate (degree 3) ==")
def cv_est(x, y, k, split_seed):
    s = -cross_val_score(poly(3), x[:, None], y,
                         cv=KFold(k, shuffle=True, random_state=split_seed),
                         scoring="neg_mean_squared_error")
    return s.mean(), s.std(ddof=1) / np.sqrt(k)
for k in [5, 10]:
    est = [cv_est(x, y, k, s)[0] for s in range(200)]
    print(f"k={k:2d} same data, 200 splits: mean={np.mean(est):.4f} sd={np.std(est, ddof=1):.4f}")
rng = np.random.default_rng(3)
for k in [5, 10]:
    est, naive_se = [], []
    for r in range(300):
        xx, yy = make_data(rng, N_TRAIN)
        m, se = cv_est(xx, yy, k, 0)
        est.append(m); naive_se.append(se)
    print(f"k={k:2d} new data each time, 300 sets: sd of CV={np.std(est, ddof=1):.4f} "
          f"mean naive SE={np.mean(naive_se):.4f}")
