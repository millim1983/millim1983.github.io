---
layout: post
title: "편향-분산 트레이드오프와 과적합 (기대 예측 오차 분해, 정규화, 교차검증)"
subtitle: "제곱오차의 기대 예측 오차를 편향제곱, 분산, 줄일 수 없는 오차로 나누고, 다항회귀 시뮬레이션으로 각 항을 추정한 뒤 릿지, 라소, K-겹 교차검증과 그 추정치의 분산, 이중 하강을 정리한다"
categories: [questions]
tags: [statistics, bias-variance-tradeoff, overfitting, expected-prediction-error, ridge-regression, lasso, cross-validation, k-fold, double-descent]
toc: true
mermaid: false
math: true
status: published
date: 2026-12-13 22:57:10 +09:00
---

이 글은 편향-분산 트레이드오프를 식과 시뮬레이션으로 정리한 스터디 노트다. [앞 글](/questions/st-02-maximum-likelihood-loss-functions/)에서 MSE 를 정규분포 가정의 음의 로그우도로, 릿지를 MAP 추정으로 유도했다. 이 글은 같은 제곱오차 기준에서 예측 오차가 어디서 생기는지 나누고, 정규화와 교차검증이 그 중 어느 항을 다루는지 본다. 근거는 Hastie, Tibshirani & Friedman 의 「The Elements of Statistical Learning」 공개본(이하 ESL) 3장과 7장, Goodfellow, Bengio & Courville 의 「Deep Learning」 공개본(이하 DL), Bengio & Grandvalet(2004), Belkin et al.(2019), scikit-learn 교차검증 문서다. 예제 출력은 모두 아래 코드를 seed 고정으로 실행한 결과다.

이 글에서 예측 오차는 학습에 쓰지 않은 새 데이터에서의 기대 제곱오차를 뜻한다. 원문의 test error, generalization error, test risk 는 모두 이 이름으로 옮긴다. 벌점 계수는 $$\lambda$$, 교차검증 폴드 수는 K, 표본 수는 N 이다.

## 1. 기대 예측 오차의 분해

ESL 7.3절은 목표값을 $$Y=f(X)+\varepsilon$$ 로 두고, $$\mathbb{E}(\varepsilon)=0$$, $$\text{Var}(\varepsilon)=\sigma_\varepsilon^2$$ 을 가정한다. 새 관측의 잡음 $$\varepsilon$$ 은 학습 데이터와 독립이다. 학습 데이터로 적합한 함수 $$\hat{f}$$ 의 점 $$x_0$$ 에서 예측 오차는 세 항으로 나뉜다(ESL 식 7.9).

$$
\text{Err}(x_0)=\mathbb{E}\big[(Y-\hat{f}(x_0))^2\mid X=x_0\big]
=\sigma_\varepsilon^2+\big[\mathbb{E}\hat{f}(x_0)-f(x_0)\big]^2+\mathbb{E}\big[\hat{f}(x_0)-\mathbb{E}\hat{f}(x_0)\big]^2
$$

첫 항은 줄일 수 없는 오차, 둘째 항은 편향제곱, 셋째 항은 분산이다. 기대값은 새 관측의 잡음과 학습 데이터 추출 두 가지에 대해 취한다. $$\hat{f}(x_0)$$ 은 학습 데이터가 바뀌면 바뀌는 확률변수다.

아래 유도 전개는 이 글의 정리다. 같은 항을 더하고 빼는 단계 두 번으로 끝난다. 이하 $$f=f(x_0)$$, $$\hat{f}=\hat{f}(x_0)$$ 로 줄여 쓴다. 먼저 $$Y-\hat{f}=(Y-f)+(f-\hat{f})$$ 로 쓰고 제곱한다. $$\varepsilon=Y-f$$ 은 평균이 0 이고 학습 데이터와 독립이므로 교차항의 기대값이 0 이다.

$$
\mathbb{E}(Y-\hat{f})^2=\sigma_\varepsilon^2+\mathbb{E}(f-\hat{f})^2
$$

다음으로 $$f-\hat{f}=(f-\mathbb{E}\hat{f})+(\mathbb{E}\hat{f}-\hat{f})$$ 로 나눈다. 앞 괄호는 상수이고 뒤 괄호의 기대값은 0 이라 교차항이 다시 사라진다. 남는 두 항이 편향제곱과 분산이다.

DL 5.4.4절은 같은 구조를 모수 추정량에 대해 $$\text{MSE}=\text{Bias}(\hat{\theta})^2+\text{Var}(\hat{\theta})$$ 로 적는다(DL 식 5.54). 같은 절은 모델 용량이 커지면 편향은 줄고 분산은 늘어 예측 오차가 U자 곡선을 그리는 경향을 그림 5.6 으로 보인다. ESL 7.3절도 모델이 복잡할수록 편향제곱은 낮아지고 분산은 높아지는 것이 보통이라고 적는다.

이 분해는 제곱오차에서 나온 결과다. ESL 7.3.1절의 시뮬레이션에서는 0-1 손실의 오분류율이 편향제곱과 분산의 합으로 나뉘지 않는다. 같은 절은 참 확률이 0.9 이고 추정 평균이 0.6 인 예를 든다. 편향제곱 $$(0.6-0.9)^2$$ 은 크지만 0.6 도 0.5 보다 커서 같은 클래스로 판정하므로 예측 오차가 0 이다.

## 2. 다항회귀 시뮬레이션

세 항을 직접 추정하려면 같은 분포에서 학습 데이터를 여러 번 뽑아야 한다. 예를 들어 참 함수 $$f(x)=\sin(2\pi x)$$ 에 표준편차 0.3 인 정규 잡음을 더한 데이터를 가정한다. 줄일 수 없는 오차는 $$0.3^2=0.09$$ 다.

- 입력은 [0, 1] 균등분포
- 학습 데이터 30건을 500번 새로 뽑아 각각 다항회귀를 적합
- 평가 점은 0.05~0.95 등간격 50개, 편향제곱과 분산은 50개 점의 평균

```text
deg= 1 bias2=0.1543 var=0.0207 sum+noise=0.2650 empirical=0.2646
deg= 3 bias2=0.0032 var=0.0125 sum+noise=0.1057 empirical=0.1050
deg= 5 bias2=0.0000 var=0.0228 sum+noise=0.1128 empirical=0.1124
deg= 9 bias2=0.0012 var=0.5921 sum+noise=0.6833 empirical=0.6854
deg=12 bias2=0.4493 var=324.0593 sum+noise=324.5987 empirical=324.6032
```

`sum+noise` 는 편향제곱, 분산, 0.09 의 합이다. `empirical` 은 매 반복마다 새 잡음을 더한 평가 목표값으로 직접 잰 예측 오차를 500개 학습 데이터에 걸쳐 평균한 값이다. 다섯 차수 모두 두 값의 차이가 0.005 이하다.

1차 다항식은 예측 오차 0.2650 중 편향제곱이 0.1543 이다. 차수를 3, 5 로 올리면 편향제곱이 0.0032, 0.0000 으로 줄고 분산은 0.0125~0.0228 에 머문다. 9차부터 분산이 0.5921 로 커지고 12차에서는 324.0593 이다. 12차는 학습 데이터 30건에 계수 13개(절편 포함)를 맞춘다. 시험한 다섯 차수(1, 3, 5, 9, 12) 중 예측 오차가 가장 작은 차수는 3 이다.

500번 평균 예측으로 계산한 편향제곱은 참 편향제곱보다 평균적으로 분산/500 만큼 크게 나온다(이 글의 정리, 표본평균의 분산 계산). 12차는 그 크기가 $$324/500\approx0.65$$ 라 0.4493 은 참 편향이 0 에 가까워도 나올 수 있는 값이다. 9차의 0.0012 도 $$0.5921/500\approx0.0012$$ 와 같은 크기다. 이 두 값만으로 차수가 높아져 편향이 다시 커졌다고 볼 수 없다.

## 3. 릿지와 라소

ESL 3.4.1절의 릿지 회귀는 잔차제곱합에 계수 제곱합 벌점 $$\lambda\sum_j\beta_j^2$$ 을 더한다(ESL 식 3.41). 해는 닫힌 형태다(ESL 식 3.44).

$$
\hat{\beta}^{\text{ridge}}=(\mathbf{X}^{\top}\mathbf{X}+\lambda\mathbf{I})^{-1}\mathbf{X}^{\top}\mathbf{y}
$$

대각에 양수 $$\lambda$$ 를 더하므로 $$\mathbf{X}^{\top}\mathbf{X}$$ 가 특이행렬이어도 역행렬이 있다. ESL 은 릿지 해가 입력의 척도에 따라 달라지므로 보통 입력을 표준화한 뒤 푼다고 적는다. 예제 코드도 다항 특징을 만든 뒤 `StandardScaler` 를 거친다.

ESL 7.3절은 릿지 예측값의 분산이 최소제곱과 같은 꼴로 계산된다고 적는다. 같은 절은 편향을 모델 편향과 추정 편향으로 나눈다(ESL 식 7.14). 모델 편향은 선형 모델 중 참 함수에 가장 가까운 근사와 참 함수의 차이다. 추정 편향은 추정값 평균과 그 근사의 차이다. ESL 은 최소제곱의 추정 편향은 0 이고, 릿지처럼 제약을 건 적합은 추정 편향을 늘리는 대신 분산을 줄인다고 적는다.

2절의 12차 다항식에 릿지를 적용한 결과는 다음과 같다. scikit-learn `Ridge` 의 `alpha` 가 위 식의 $$\lambda$$ 다.

| λ | 편향제곱 | 분산 | 합 + 0.09 | 직접 잰 예측 오차 |
|---|---|---|---|---|
| 0.0001 | 0.0002 | 0.1070 | 0.1972 | 0.1985 |
| 0.01 | 0.0031 | 0.0328 | 0.1259 | 0.1263 |
| 0.1 | 0.0194 | 0.0212 | 0.1306 | 0.1304 |
| 1 | 0.0598 | 0.0256 | 0.1754 | 0.1750 |
| 10 | 0.1112 | 0.0154 | 0.2166 | 0.2159 |

λ 를 키우면 편향제곱은 0.0002 에서 0.1112 로 단조 증가한다. λ 0.0001~0.1 구간에서 분산은 0.1070 에서 0.0212 로 줄고, 그 뒤로는 0.015~0.026 범위에서 오르내린다. 예측 오차는 λ 0.01 에서 0.1259 로 가장 작다. λ 0.0001 만 넣어도 12차 분산은 0.1070 이다(벌점 없을 때 324.0593).

라소는 벌점을 계수 절대값 합 $$\lambda\sum_j|\beta_j|$$ 로 바꾼다(ESL 식 3.52). ESL 3.4.2절은 이 제약 때문에 일부 계수가 정확히 0 이 되어 연속적인 변수 선택처럼 작동한다고 적는다. 아래는 학습 데이터 하나에서 12차 특징의 0 이 아닌 계수 수다.

```text
alpha=0.001 nonzero=4/12
alpha=0.01 nonzero=2/12
alpha=0.1 nonzero=2/12
ridge alpha=0.01 nonzero=12/12
```

이 데이터에서 릿지는 12개를 모두 남긴다. 라소는 λ 0.001 에서 4개, 0.01 과 0.1 에서 2개를 남긴다. 두 벌점의 사전분포 해석(정규분포와 라플라스 분포)은 앞 글 7절에 있다.

## 4. K-겹 교차검증

λ 나 차수 같은 조절 모수를 고르려면 예측 오차를 추정해야 한다. ESL 7.10.1절의 K-겹 교차검증은 표본 N개를 K개 폴드(fold)로 나누고, 폴드 하나를 빼고 적합한 모델로 그 폴드를 예측한다. 이를 K번 반복해 오차를 평균한다(ESL 식 7.48).

$$
\text{CV}(\hat{f})=\frac{1}{N}\sum_{i=1}^{N}L\big(y_i,\hat{f}^{-\kappa(i)}(x_i)\big)
$$

$$\kappa(i)$$ 는 표본 $$i$$ 가 속한 폴드 번호이고, $$\hat{f}^{-\kappa(i)}$$ 는 그 폴드를 빼고 적합한 모델이다. ESL 은 K=5 또는 10 을 권한다. K=N(leave-one-out, LOO)은 거의 비편향이지만 N개 학습 데이터가 서로 비슷해 분산이 클 수 있다고 설명한다. K=5 는 분산이 작지만, 학습 곡선(학습 데이터 수에 따른 오차 곡선)이 그 표본 수 근처에서 아직 내려가는 중이면 예측 오차를 과대추정한다. scikit-learn 교차검증 문서도 LOO 의 분산 문제를 들어 5겹이나 10겹을 권하는 저자와 실증 결과가 많다고 적는다.

ESL 7.10.2절은 잘못된 사용 예를 든다. 예는 두 클래스가 같은 비율인 표본 50개와 클래스와 무관한 예측변수 5,000개다. 참 예측 오차는 어떤 분류기든 50% 다. 전체 데이터로 상관이 높은 변수 100개를 먼저 고르고 1-최근접 이웃 분류기를 교차검증하면, 50번 시뮬레이션의 평균 CV 오차가 3% 로 나온다. 변수 선택이 검증 폴드까지 이미 본 상태이기 때문이다. scikit-learn 문서는 표준화나 특징 선택 같은 전처리도 학습 폴드에서만 학습해야 하며, `Pipeline` 으로 묶으면 교차검증 안에서 그렇게 된다고 적는다. 같은 문서는 교차검증을 쓰더라도 최종 평가용 검사셋은 따로 떼어 두라고 적는다. 같은 문서의 `GroupKFold` 는 같은 대상에서 나온 표본이 학습 폴드와 검사 폴드에 동시에 들어가지 않게 나눈다.

아래 표는 학습 데이터 30건 하나에서 10겹 교차검증 값(CV10)과, 같은 모델의 조건부 예측 오차를 비교한다. 조건부 예측 오차는 이 학습 데이터 하나로 적합한 모델을 새 데이터 10만 건으로 잰 값이다. 2절의 empirical 은 학습 데이터 500개에 대한 평균이므로 다른 양이다.

| 차수 | CV10 | 폴드별 표준편차 | 조건부 예측 오차 |
|---|---|---|---|
| 1 | 0.2493 | 0.1366 | 0.2988 |
| 3 | 0.1239 | 0.0555 | 0.1026 |
| 5 | 0.1147 | 0.0755 | 0.1076 |
| 9 | 0.3273 | 0.5470 | 0.3218 |
| 12 | 55.0862 | 164.4146 | 1.7278 |

CV10 은 5차를, 조건부 예측 오차는 3차를 가장 작게 매긴다. 3차와 5차의 차이는 CV10 에서 0.0092, 조건부 예측 오차에서 0.0050 이다. 이 차이는 폴드별 표준편차를 $$\sqrt{10}$$ 으로 나눈 표준오차(3차 0.0176, 5차 0.0239)보다도 작다. ESL 7.10절의 1-표준오차 규칙은 최소 오차에서 표준오차 하나 이내인 모델 중 가장 단순한 모델을 고른다. 이 표에 적용하면 기준은 0.1147+0.0239=0.1386 이고, 그 안에 드는 가장 단순한 모델은 3차다.

12차의 CV10 55.09 는 폴드 하나(3건)의 오차 522.46 이 평균을 끌어올린 값이다. 나머지 9개 폴드 중 가장 큰 값은 25.77 이다. 8절 코드가 같은 분할의 폴드별 오차를 출력한다.

## 5. 교차검증 추정치의 분산

교차검증 값도 데이터 하나에서 계산한 추정값이다. 학습 데이터 집합을 $$\mathcal{T}$$ 라 하자. ESL 7.12절은 교차검증이 주어진 $$\mathcal{T}$$ 에서의 조건부 예측 오차 $$\text{Err}_{\mathcal{T}}$$ 보다, 학습 데이터를 새로 뽑는 것까지 평균한 기대 예측 오차 $$\text{Err}$$ 를 추정한다고 정리한다. Bengio & Grandvalet(2004)은 K-겹 교차검증 추정치의 분산에 대해 모든 분포에서 성립하는 비편향 추정량이 없다는 정리를 증명했다. 같은 논문은 학습 폴드와 검사 폴드가 겹쳐 생기는 오차 상관을 무시한 단순 분산 추정이 분산을 크게 과소추정할 수 있다고 적는다.

아래는 3차 다항식의 CV 값이 흔들리는 두 가지 변동이다. 출력의 k 가 폴드 수 K 다.

```text
k= 5 same data, 200 splits: mean=0.1160 sd=0.0126
k=10 same data, 200 splits: mean=0.1134 sd=0.0061
k= 5 new data each time, 300 sets: sd of CV=0.0401 mean naive SE=0.0294
k=10 new data each time, 300 sets: sd of CV=0.0345 mean naive SE=0.0277
```

첫 두 줄은 데이터는 그대로 두고 폴드 분할만 200번 바꾼 결과다. 분할에서 오는 표준편차는 5겹 0.0126, 10겹 0.0061 이다. 뒤 두 줄은 학습 데이터 30건을 300번 새로 뽑은 결과다. CV 값의 실제 표준편차는 5겹 0.0401, 10겹 0.0345 다. 폴드별 오차의 표준편차를 $$\sqrt{K}$$ 로 나눈 단순 표준오차는 평균 0.0294, 0.0277 로 실제보다 작다. 이 설정에서 단순 표준오차는 실제 표준편차의 약 0.73배(5겹), 0.80배(10겹)다. 방향은 Bengio & Grandvalet 의 결론과 같다.

이 시뮬레이션이 잰 값은 모델 하나(3차)의 CV 변동뿐이다. 두 모델은 같은 데이터와 같은 분할을 쓰므로 차이의 변동은 따로 재야 한다. 이 글은 두 모델의 CV 차이가 단순 표준오차 한두 개 안이면 순서를 단정하지 않는 쪽으로 읽는다. 오차 비율의 구간 추정은 [분류 모델 평가 지표의 통계](/questions/st-03-classification-metrics-statistics/) 6~7절의 Wilson 구간과 부트스트랩을 참고한다.

## 6. 이중 하강

Belkin et al.(2019)은 모델 용량을 보간 임계점(학습 데이터를 정확히 맞추는 지점) 너머로 키우면 예측 오차(논문 표기 test risk)가 다시 내려가는 이중 하강(double descent) 곡선을 보고했다. 논문 그림 1(b)는 임계점 왼쪽을 고전적인 U자 구간, 오른쪽을 학습 오차 0 인 보간 구간으로 나눈다.

논문 2절 실험 중 하나(그림 2)는 MNIST 부분집합(표본 10,000건, 10클래스)에 무작위 푸리에 특징(RFF) 모델을 제곱손실로 적합한 것이다. 해가 여럿이면 계수의 L2 노름이 가장 작은 해를 고른다. 그림 2에서 예측 오차는 특징 수가 표본 수와 같은 지점에서 정점을 찍고, 특징 수가 더 커지면 다시 줄어든다. 논문은 그 원인으로 특징 수가 커질수록 데이터를 맞추는 해 중 노름이 더 작은 매끄러운 함수를 찾을 수 있다는 점을 든다.

이 글의 범위는 여기까지다. 2~5절 시뮬레이션은 계수 수가 표본 수(30)보다 적은 고전 구간만 다룬다. 2절의 12차 다항식도 계수 13개라 보간 임계점에 이르지 않는다. 이 글은 1절 분해식을 제곱오차에서 늘 성립하는 항등식으로 보고, 이중 하강은 용량에 따른 예측 오차의 모양이 U자 설명과 다르다는 보고로 읽는다. Belkin et al. 2절의 RFF 실험은 최소 노름 해를 고른 조건에서 이 곡선을 보고했다. 이 글은 논문의 다른 모델 실험은 다루지 않는다.

## 7. 통계적 배경: 무엇을 추정하는가

1절의 세 항은 모두 기대값이라 데이터 하나로는 직접 관측할 수 없다. 2~3절은 참 함수를 알고 데이터를 반복 생성할 수 있는 시뮬레이션이어서 계산이 가능했다. 이 글은 실제 데이터에서 비교에 쓰는 값을 교차검증이나 검사셋으로 추정한 예측 오차로 본다. 참 함수를 모르므로 편향제곱을 따로 떼어 낼 수 없다.

비교에는 5절의 분산이 따라붙는다. ESL 7.10절의 1-표준오차 규칙은 그 분산을 고려해 더 단순한 모델 쪽으로 기우는 규칙이다. DL 5.4.4절은 편향이 큰 추정량과 분산이 큰 추정량 사이에서 고르는 가장 흔한 방법으로 교차검증을 든다.

## 8. 예제 코드

실행 환경은 Python 3.14, NumPy 2.3.5, scikit-learn 1.8.0 이다. 실행 시간은 약 30초다. 출력의 alpha 는 $$\lambda$$, k 는 K 다.

```python
import numpy as np
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import KFold, cross_val_score

f = lambda x: np.sin(2 * np.pi * x)
SIGMA, N_TRAIN, R = 0.3, 30, 500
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
    preds, test_mse = np.empty((R, len(x_test))), np.empty(R)
    for r in range(R):
        x, y = make_data(rng, N_TRAIN)
        preds[r] = model_fn().fit(x[:, None], y).predict(x_test[:, None])
        y_new = f(x_test) + rng.normal(0, SIGMA, len(x_test))
        test_mse[r] = np.mean((y_new - preds[r]) ** 2)
    bias2 = np.mean((preds.mean(0) - f(x_test)) ** 2)
    var = np.mean(preds.var(0))
    return bias2, var, test_mse.mean()

for d in [1, 3, 5, 9, 12]:
    b, v, e = bias_variance(lambda: poly(d))
    print(f"deg={d:2d} bias2={b:.4f} var={v:.4f} sum+noise={b+v+SIGMA**2:.4f} empirical={e:.4f}")
for a in [1e-4, 1e-2, 1e-1, 1.0, 10.0]:
    b, v, e = bias_variance(lambda: poly(12, "ridge", a))
    print(f"alpha={a:g} bias2={b:.4f} var={v:.4f} sum+noise={b+v+SIGMA**2:.4f} empirical={e:.4f}")

rng = np.random.default_rng(1)
x, y = make_data(rng, N_TRAIN)
for a in [1e-3, 1e-2, 1e-1]:
    coef = poly(12, "lasso", a).fit(x[:, None], y)[-1].coef_
    print(f"alpha={a:g} nonzero={np.sum(np.abs(coef) > 1e-8)}/12")
coef = poly(12, "ridge", 1e-2).fit(x[:, None], y)[-1].coef_
print(f"ridge alpha=0.01 nonzero={np.sum(np.abs(coef) > 1e-8)}/12")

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
```

## AI와 사람의 역할

AI 에이전트는 ESL, DL 공개본과 Belkin et al.(2019), Bengio & Grandvalet(2004) PDF, scikit-learn 문서에서 해당 절의 식과 문장을 추출했다. 시뮬레이션 코드를 seed 고정으로 실행하고 출력을 표로 옮겼다.

사람은 이 글의 정리로 표시한 해석을 확인한다. 1절 유도 전개, 2절 편향제곱 치우침, 5절 끝의 읽는 방법, 6절의 항등식 해석, 7절의 실제 데이터 비교 기준이 해당한다. 실제 과제에서 어느 정도 예측 오차 차이를 의미 있게 볼지, 폴드를 무엇 단위(표본, 대상, 기간)로 나눌지는 데이터 수집 구조를 아는 사람이 정한다.

## 참고 자료

- Hastie, T., Tibshirani, R., & Friedman, J. (2009). The Elements of Statistical Learning (2nd ed., 12th printing). Springer. 3.4.1~3.4.2절(식 3.41, 3.44, 3.52), 7.3절(식 7.9, 7.14), 7.3.1절, 7.10절(식 7.48), 7.12절. https://hastie.su.domains/ElemStatLearn/
- Goodfellow, I., Bengio, Y., & Courville, A. (2016). Deep Learning. MIT Press. 5.4.4절(식 5.54, 그림 5.6). https://www.deeplearningbook.org/contents/ml.html
- Bengio, Y., & Grandvalet, Y. (2004). No Unbiased Estimator of the Variance of K-Fold Cross-Validation. Journal of Machine Learning Research, 5, 1089-1105. https://www.jmlr.org/papers/volume5/grandvalet04a/grandvalet04a.pdf
- Belkin, M., Hsu, D., Ma, S., & Mandal, S. (2019). Reconciling modern machine-learning practice and the classical bias-variance trade-off. PNAS, 116(32), 15849-15854. arXiv:1812.11118. 그림 1, 그림 2, 2절. https://arxiv.org/abs/1812.11118
- scikit-learn 문서. 3.1 Cross-validation: evaluating estimator performance (1.9.1). https://scikit-learn.org/stable/modules/cross_validation.html
