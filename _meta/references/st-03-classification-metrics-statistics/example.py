import numpy as np
from scipy import stats
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import (accuracy_score, roc_auc_score,
                             average_precision_score, confusion_matrix)

X, y = make_classification(n_samples=20000, n_features=20, n_informative=5,
                           weights=[0.99, 0.01], class_sep=2.0,
                           flip_y=0.0, random_state=42)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.5,
                                      stratify=y, random_state=42)
s = LogisticRegression(max_iter=1000).fit(Xtr, ytr).predict_proba(Xte)[:, 1]
pred = (s >= 0.5).astype(int)

tn, fp, fn, tp = confusion_matrix(yte, pred).ravel()
print("TN FP FN TP:", tn, fp, fn, tp)
print("baseline acc:", accuracy_score(yte, np.zeros_like(yte)))
print("accuracy:", accuracy_score(yte, pred))
print("ROC-AUC: %.3f  AP: %.3f" % (roc_auc_score(yte, s),
                                   average_precision_score(yte, s)))

def wilson(k, n):
    ci = stats.binomtest(k, n).proportion_ci(0.95, method="wilson")
    return round(float(ci.low), 3), round(float(ci.high), 3)

print("recall", round(tp / (tp + fn), 3), wilson(tp, tp + fn))
print("precision", round(tp / (tp + fp), 3), wilson(tp, tp + fp))

rng = np.random.default_rng(0)
auc_b, ap_b = [], []
for _ in range(2000):
    i = rng.integers(0, len(yte), len(yte))
    auc_b.append(roc_auc_score(yte[i], s[i]))
    ap_b.append(average_precision_score(yte[i], s[i]))
print("boot ROC-AUC 95%:", np.round(np.percentile(auc_b, [2.5, 97.5]), 3))
print("boot AP 95%:", np.round(np.percentile(ap_b, [2.5, 97.5]), 3))
