import sys
import numpy as np
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import KFold, cross_val_score
f = lambda x: np.sin(2*np.pi*x)
rng = np.random.default_rng(2)
x = rng.uniform(0,1,30); y = f(x)+rng.normal(0,0.3,30)
m = make_pipeline(PolynomialFeatures(12, include_bias=False), StandardScaler(), LinearRegression())
cv = -cross_val_score(m, x[:,None], y, cv=KFold(10, shuffle=True, random_state=0), scoring="neg_mean_squared_error")
print(np.round(np.sort(cv),3))
