---
layout: post
title: "분류 모델 평가 지표의 통계 (정밀도, 재현율, ROC-AUC, 신뢰구간)"
subtitle: "혼동행렬에서 지표를 유도하고, 불균형 데이터에서 정확도와 ROC-AUC 가 가리는 오경보, 지표 값의 불확실성을 이항 비율 신뢰구간과 부트스트랩으로 다룬다"
categories: [questions]
tags: [statistics, classification-metrics, precision-recall, roc-auc, pr-auc, confidence-interval, wilson-interval, bootstrap, imbalanced-data]
toc: true
mermaid: false
math: true
status: published
date: 2026-12-13 00:09:47 +09:00
---

이 글은 이진 분류 모델의 평가 지표를 통계 관점에서 정리한 스터디 노트다. 정리 순서는 혼동행렬, 정확도의 기준선, ROC 곡선과 PR 곡선, 지표 값의 신뢰구간이다. 근거는 글 끝 참고 자료의 교과서, 원논문, scikit-learn 공식 문서다. 예제 코드의 출력은 모두 아래 코드를 seed 고정으로 실행한 결과다.

## 1. 혼동행렬과 기본 지표

이진 분류기는 점수 $$s(x)$$ 를 내고, 임계값 $$t$$ 이상이면 양성으로 판정한다. 검사셋의 판정 결과를 실제 정답과 교차하면 2x2 혼동행렬이 나온다.

| | 실제 양성 | 실제 음성 |
|---|---|---|
| 양성 판정 | TP (참양성) | FP (거짓양성) |
| 음성 판정 | FN (거짓음성) | TN (참음성) |

주요 지표는 이 네 칸의 비율이다.

$$
\text{Accuracy}=\frac{TP+TN}{TP+FP+FN+TN},\quad
\text{Precision}=\frac{TP}{TP+FP},\quad
\text{Recall}=\frac{TP}{TP+FN}
$$

$$
\text{FPR}=\frac{FP}{FP+TN},\quad
F_1=\frac{2\cdot\text{Precision}\cdot\text{Recall}}{\text{Precision}+\text{Recall}}
$$

재현율(recall)은 TPR(true positive rate), 민감도(sensitivity)와 같은 값이다. 1-FPR 은 특이도(specificity)다.

Fawcett(2006) 4.2절은 이 지표들을 분모가 어느 열에서 오는지로 구분한다. 재현율과 FPR 은 각각 실제 양성 열, 실제 음성 열 하나만 쓴다. 정확도와 정밀도는 두 열의 값을 함께 쓴다. 그래서 정확도와 정밀도는 모델이 그대로여도 검사셋의 클래스 비율이 바뀌면 값이 바뀐다. 이 구분이 뒤에 나오는 불균형 데이터 문제의 출발점이다.

## 2. 정확도의 기준선

정확도는 클래스 비율에 따라 기준선이 달라진다. 양성 비율을 $$\pi$$ 라 하면, 모든 표본을 음성으로 판정하는 분류기의 정확도는 $$1-\pi$$ 다. 예를 들어 양성 비율 1% 인 검사셋을 가정하자. 아무것도 찾지 못하는 분류기도 정확도 99% 를 얻는다.

따라서 정확도는 다수 클래스 기준선과 나란히 놓아야 해석할 수 있다. 정확도가 99% 를 조금 넘는다는 값만으로는 모델이 양성을 몇 건 찾았는지 알 수 없다. 5절 예제의 정확도 99.08% 가 그런 경우다.

## 3. ROC 곡선과 AUC

ROC 곡선은 임계값 $$t$$ 를 바꿔 가며 (FPR, TPR) 점을 이은 곡선이다. AUC 는 그 아래 면적이다. Fawcett(2006) 7절은 AUC 가 다음 확률과 같다고 정리한다.

$$
\text{AUC}=P\big(s(X^{+})>s(X^{-})\big)
$$

$$X^{+}$$ 는 무작위로 뽑은 양성 표본, $$X^{-}$$ 는 무작위로 뽑은 음성 표본이다. 즉 AUC 는 순위 지표이고, Wilcoxon 순위합 검정 통계량과 같은 값이다. 무작위 분류기의 AUC 는 0.5 다.

ROC 곡선의 두 축은 각각 한 열만 쓰는 비율이므로 클래스 비율이 바뀌어도 곡선이 바뀌지 않는다(Fawcett 2006, 4.2절). 이 성질은 장점이다. 동시에 불균형 데이터에서 함정이 된다. FPR 의 분모는 음성 전체 수다. 음성이 매우 많으면 FPR 이 작아도 FP 의 절대 수는 크다.

예를 들어 양성 100건, 음성 9,900건인 검사셋에서 어떤 임계값의 TPR 이 0.8, FPR 이 0.02 라고 가정하자. ROC 공간에서 이 점은 왼쪽 위에 가깝다. 그러나 TP 는 80건, FP 는 $$0.02\times9900=198$$ 건이다. 정밀도는 $$80/278\approx0.29$$ 다. 양성 판정 10건 중 7건이 오경보다. ROC 곡선은 이 사실을 직접 보여 주지 않는다.

## 4. PR 곡선과 Average Precision

PR 곡선은 임계값을 바꿔 가며 (Recall, Precision) 점을 이은 곡선이다. 정밀도가 실제 음성 열의 FP 를 분모에 넣으므로 클래스 비율이 곡선에 그대로 반영된다.

Saito & Rehmsmeier(2015)는 불균형 데이터에서 ROC 곡선이 분류 성능을 실제보다 좋게 읽히게 할 수 있고, PR 곡선이 양성 판정 중 참양성의 비율을 직접 보여 주므로 더 많은 정보를 준다고 결론 내렸다. 두 곡선의 관계는 Davis & Goadrich(2006)가 정리했다. 같은 데이터에서 한 분류기의 ROC 곡선이 다른 분류기를 전 구간에서 지배하면 PR 곡선에서도 지배한다.

기준선도 다르다. ROC-AUC 의 무작위 기준선은 클래스 비율과 무관하게 0.5 다. PR 곡선의 무작위 기준선은 정밀도가 양성 비율 $$\pi$$ 인 수평선이다. 양성 1% 데이터에서 PR 곡선 면적 0.4 는 무작위 기준 0.01 의 40배다. 값을 읽을 때 기준선을 함께 적어야 한다.

PR 곡선의 면적은 계산 방식이 여러 가지다. scikit-learn 의 `average_precision_score` 는 다음 식으로 계산한다.

$$
\text{AP}=\sum_{n}(R_n-R_{n-1})\,P_n
$$

$$P_n$$, $$R_n$$ 은 n번째 임계값의 정밀도와 재현율이다. scikit-learn 문서는 이 구현이 보간을 하지 않으며, 사다리꼴 규칙으로 선형 보간한 면적은 지나치게 낙관적일 수 있다고 적는다. 논문이나 보고서에서 PR-AUC 를 비교할 때는 어느 계산법인지 확인해야 한다.

## 5. 예제: 양성 1% 데이터

scikit-learn 의 `make_classification` 으로 양성 비율 1% 의 합성 데이터 20,000건을 만들고, 절반을 검사셋으로 나눠 로지스틱 회귀를 평가한다. 실행 환경은 Python 3.14, scikit-learn 1.8.0, SciPy 1.17.1, NumPy 2.3.5 다.

```python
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
```

실행 결과는 다음과 같다.

```text
TN FP FN TP: 9888 12 80 20
baseline acc: 0.99
accuracy: 0.9908
ROC-AUC: 0.970  AP: 0.403
recall 0.2 (0.133, 0.289)
precision 0.625 (0.453, 0.771)
boot ROC-AUC 95%: [0.954 0.982]
boot AP 95%: [0.308 0.51 ]
```

검사셋 10,000건 중 양성은 100건이다. 임계값 0.5 에서 정확도는 99.08% 이고, 전부 음성으로 판정하는 기준선 99.00% 와 0.08%p 차이다. 양성 100건 중 찾은 것은 20건이다. 같은 모델의 ROC-AUC 는 0.970 으로 높고, AP 는 0.403 이다. ROC-AUC 는 순위가 대체로 맞는다는 사실을 보여 주고, AP 는 상위 점수 구간에도 음성이 섞여 있다는 사실을 보여 준다. 임계값 0.5 에서 양성 판정 32건 중 12건이 실제 음성이다. 세 지표 모두 같은 점수 벡터에서 나왔다.

## 6. 지표 값도 추정값이다: 이항 비율 신뢰구간

검사셋은 모집단에서 뽑은 표본 하나다. 정확도, 재현율, 정밀도는 모두 「n번 시행 중 성공 k번」 형태의 비율이므로, 모집단 값 $$p$$ 의 추정값 $$\hat{p}=k/n$$ 으로 볼 수 있다. 각 표본이 독립이라는 가정 아래 $$k$$ 는 이항분포 $$\text{Bin}(n,p)$$ 를 따른다. 분모 $$n$$ 은 지표마다 다르다. 정확도는 검사셋 전체, 재현율은 실제 양성 수, 정밀도는 양성 판정 수다.

교과서에서 흔히 쓰는 Wald 구간은 정규근사 $$\hat{p}\pm z\sqrt{\hat{p}(1-\hat{p})/n}$$ 이다. Brown, Cai & DasGupta(2001)는 이 구간의 실제 포함 확률이 불규칙하게 출렁이고, 교과서가 안전하다고 안내하는 표본 크기에서도 그 문제가 남는다는 점을 보였다. 대안으로 n 이 작을 때는 Wilson 구간이나 Jeffreys 구간을, n 이 클 때는 Agresti-Coull 구간을 권했다. Wilson(1927) 구간은 다음과 같다.

$$
\tilde{p}=\frac{\hat{p}+\frac{z^2}{2n}}{1+\frac{z^2}{n}},\qquad
\tilde{p}\pm\frac{z}{1+\frac{z^2}{n}}\sqrt{\frac{\hat{p}(1-\hat{p})}{n}+\frac{z^2}{4n^2}}
$$

95% 구간이면 $$z\approx1.96$$ 이다. Wilson 구간은 중심이 0.5 쪽으로 당겨지고, $$\hat{p}$$ 가 0 이나 1 에 가까워도 구간이 [0, 1] 밖으로 나가지 않는다. SciPy 에서는 `binomtest(k, n).proportion_ci(method="wilson")` 로 계산한다.

5절 예제에 적용하면 재현율 0.20 의 95% Wilson 구간은 [0.133, 0.289] 다. 분모가 실제 양성 100건뿐이어서 검사셋이 10,000건이어도 구간 폭이 약 0.16 이다. 정밀도 0.625 는 분모가 양성 판정 32건이어서 구간이 [0.453, 0.771] 로 더 넓다. 불균형 데이터에서는 검사셋 전체가 커도 재현율과 정밀도의 구간 폭이 충분히 줄지 않는다. 소수 클래스의 건수가 구간 폭을 정한다.

## 7. 부트스트랩 신뢰구간

ROC-AUC, AP, F1 은 단순 비율이 아니므로 이항 구간 공식을 바로 쓸 수 없다. 이때는 Efron(1979)의 부트스트랩을 쓴다. 절차는 다음과 같다.

1. 검사셋 n건에서 복원추출로 n건을 다시 뽑는다.
2. 뽑힌 표본으로 지표를 계산한다.
3. 1~2단계를 B번 반복한다(예제는 B=2,000).
4. B개 값의 2.5 백분위수와 97.5 백분위수를 95% 구간으로 쓴다(백분위수 구간).

예제의 ROC-AUC 95% 부트스트랩 구간은 [0.954, 0.982], AP 는 [0.308, 0.510] 이다. AP 구간이 상대적으로 넓다. AP 는 상위 점수 구간의 소수 양성 순서에 민감하고, 양성이 100건뿐이기 때문이다.

부트스트랩을 쓸 때 확인할 조건이 있다. 표본이 독립이어야 한다. 같은 환자의 여러 영상, 같은 설비의 연속 측정처럼 묶인 데이터는 묶음 단위로 재표집해야 한다. 소수 클래스가 매우 적으면 어떤 재표본에는 양성이 0건일 수 있으므로 층화 재표집을 검토한다. 백분위수 구간은 분포가 치우치면 포함 확률이 떨어질 수 있다. Efron & Tibshirani(1993)는 이를 보정한 BCa 구간을 다룬다. SciPy 의 `scipy.stats.bootstrap` 은 BCa 를 기본 방법으로 제공한다.

## 8. 검사셋 크기와 신뢰구간 폭

관측 정확도가 95% 일 때 검사셋 크기별 95% Wilson 구간을 계산하면 다음과 같다. 6절 Wilson 공식을 같은 환경에서 계산한 값이다.

| 검사셋 크기 n | 95% Wilson 구간 | 구간 폭 |
|---|---|---|
| 100 | [0.8882, 0.9785] | 0.0902 |
| 400 | [0.9240, 0.9674] | 0.0434 |
| 1,000 | [0.9347, 0.9619] | 0.0272 |
| 4,000 | [0.9428, 0.9563] | 0.0135 |
| 10,000 | [0.9456, 0.9541] | 0.0085 |

구간 폭은 대략 $$1/\sqrt{n}$$ 에 비례해 줄어든다. 폭을 절반으로 줄이려면 검사셋이 4배 필요하다. 거꾸로 목표 오차 한계 $$E$$ 에서 필요한 크기를 정규근사로 구할 수 있다.

$$
n\approx\frac{z^2\,p(1-p)}{E^2}
$$

예를 들어 예상 정확도 95% 에서 오차 한계를 ±1%p 로 잡는다고 가정하자. $$1.96^2\times0.95\times0.05/0.01^2\approx1{,}825$$ 이므로 약 1,825건이 필요하다. 같은 검사셋에서 두 모델의 정확도 차이를 검정할 때는 두 모델의 판정이 표본마다 짝지어 있으므로 독립 표본 비율 검정 대신 McNemar(1947) 검정 같은 짝지은 비교 방법을 쓴다.

## 9. 성과지표에 「정확도 95%」를 쓸 때 함께 밝힐 조건

「정확도 95% 이상」처럼 숫자 하나만 적은 지표 문장은 같은 조건에서 다시 측정할 수 없다. 1~8절을 근거로 하면 그 숫자를 재현 가능하게 만드는 데 다음 조건이 필요하다.

| 조건 | 적는 내용 | 근거 절 |
|---|---|---|
| 검사셋 크기 | 전체 건수, 클래스별 건수 | 6, 8절 |
| 클래스 비율 | 양성 비율, 다수 클래스 기준선 정확도 | 2절 |
| 지표 정의 | 정확도인지 재현율인지, 양성 클래스가 무엇인지 | 1절 |
| 임계값 | 판정 임계값과 그 선정 방법 | 3, 5절 |
| 불균형 보조 지표 | 재현율, 정밀도, PR-AUC(AP) 와 계산법 | 4, 5절 |
| 신뢰구간 | 구간 방법(Wilson, 부트스트랩)과 신뢰수준 | 6, 7절 |
| 검사셋 구성 | 학습 데이터와의 분리 방식, 수집 기간, 표본 독립성 | 7절 |

예를 들어 「정확도 95%」 를 다음처럼 적을 수 있다. 「독립 검사셋 1,000건(양성 300건, 음성 700건)에서 정확도 95.0%(95% Wilson 구간 93.5~96.2%), 양성 재현율과 정밀도 병기, 임계값 0.5」. 이 문장의 건수는 설명을 위한 가정값이다.

계산 자체는 코드가 한다. 혼동행렬, Wilson 구간, 부트스트랩 구간은 5절 코드 40줄 안에서 모두 나온다. 어느 클래스를 양성으로 둘지, 오경보와 놓침 중 어느 비용이 큰지, 검사셋이 실제 운영 데이터를 대표하는지는 데이터 밖의 정보다. 이 판단은 지표를 정하는 사람이 문서에 적어야 한다.

## 참고 자료

- Fawcett, T. (2006). An introduction to ROC analysis. Pattern Recognition Letters, 27(8), 861-874. 4.2절 Class skew, 7절 AUC
- Saito, T., & Rehmsmeier, M. (2015). The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets. PLoS ONE, 10(3), e0118432.
- Davis, J., & Goadrich, M. (2006). The relationship between Precision-Recall and ROC curves. Proceedings of ICML 2006, 233-240.
- Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. Journal of the American Statistical Association, 22(158), 209-212.
- Brown, L. D., Cai, T. T., & DasGupta, A. (2001). Interval estimation for a binomial proportion. Statistical Science, 16(2), 101-133.
- McNemar, Q. (1947). Note on the sampling error of the difference between correlated proportions or percentages. Psychometrika, 12(2), 153-157.
- Efron, B. (1979). Bootstrap methods: another look at the jackknife. The Annals of Statistics, 7(1), 1-26.
- Efron, B., & Tibshirani, R. J. (1993). An Introduction to the Bootstrap. Chapman & Hall.
- scikit-learn 문서. `average_precision_score`, 3.4 Metrics and scoring. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html
- SciPy 문서. `scipy.stats.binomtest`, `scipy.stats.bootstrap`. https://docs.scipy.org/doc/scipy/reference/stats.html
