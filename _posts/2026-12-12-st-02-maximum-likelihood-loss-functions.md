---
layout: post
title: "최대우도추정과 손실 함수 (교차 엔트로피, 평균제곱오차, 음의 로그우도)"
subtitle: "출력 분포 가정에서 이진 교차 엔트로피, 다중 클래스 교차 엔트로피, MSE, MAE 를 유도하고, 정규화를 MAP 로, 클래스 불균형 손실을 가중 교차 엔트로피와 focal loss 로 정리한다"
categories: [questions]
tags: [statistics, maximum-likelihood, negative-log-likelihood, cross-entropy, mean-squared-error, mean-absolute-error, map-estimation, regularization, focal-loss, class-imbalance]
toc: true
mermaid: false
math: true
status: published
date: 2026-12-12 00:54:34 +09:00
---

이 글은 손실 함수를 최대우도추정에서 유도하는 스터디 노트다. [앞 글](/questions/st-01-probability-distributions-model-outputs/)에서 모델 출력을 베르누이 분포, 범주형 분포, 정규분포의 모수로 읽었다. 이 글은 분포 가정마다 손실(교차 엔트로피, 평균제곱오차 MSE, 평균절대오차 MAE)을 유도한다. 이어서 정규화를 MAP 추정으로 해석하고, 클래스 불균형에 쓰는 가중 교차 엔트로피와 focal loss 를 다룬다. 근거는 Bishop 의 「Pattern Recognition and Machine Learning」(이하 PRML), Goodfellow, Bengio & Courville 의 「Deep Learning」 공개본(이하 DL), Hastie, Tibshirani & Friedman 의 「The Elements of Statistical Learning」 공개본(이하 ESL), Lin et al.(2017) 원논문이다. 예제 출력은 모두 아래 코드를 seed 고정으로 실행한 결과다.

이 글의 기호는 다음처럼 한 뜻으로 쓴다. $$\sigma(\cdot)$$ 는 시그모이드, $$z$$ 는 로짓, $$\mu$$ 는 모델이 출력한 확률, $$\beta$$ 는 정규분포 잡음의 정밀도(분산의 역수), $$\tau^2$$ 은 계수 사전분포의 분산이다. 원문 기호는 괄호로 밝힌다.

## 1. 우도와 로그우도

데이터 $$m$$ 건 $$x^{(1)},\dots,x^{(m)}$$ 이 알 수 없는 같은 분포에서 서로 독립으로 뽑혔고(i.i.d.), 모수 $$\theta$$ 를 가진 모델 분포 $$p_{\text{model}}(x;\theta)$$ 로 이 데이터를 설명한다고 하자. 우도(likelihood)는 관측 데이터가 나올 확률(연속 변수면 확률밀도)을 $$\theta$$ 의 함수로 본 값이다. 최대우도추정(MLE)은 이 값을 최대로 만드는 $$\theta$$ 를 고른다(DL 식 5.56, 5.57).

$$
\theta_{\text{ML}}=\arg\max_{\theta}\prod_{i=1}^{m}p_{\text{model}}(x^{(i)};\theta)
$$

로그는 단조 증가 함수라 최대점을 바꾸지 않으므로, 로그를 취하면 $$\theta_{\text{ML}}=\arg\max_\theta\sum_{i=1}^{m}\log p_{\text{model}}(x^{(i)};\theta)$$ 이다(DL 식 5.58). 경험분포 $$\hat{p}_{\text{data}}$$ 는 학습 데이터 m 건에 각각 1/m 확률을 주는 분포다. 합에 1/m 을 곱하면 이 분포에 대한 기대값이 된다(DL 식 5.59).

$$
\theta_{\text{ML}}=\arg\max_{\theta}\ \mathbb{E}_{x\sim\hat{p}_{\text{data}}}\log p_{\text{model}}(x;\theta)
$$

최소화 문제로 쓰려면 부호를 바꾼 음의 로그우도(NLL)를 손실로 둔다. 지도학습에서는 입력 $$x$$ 가 주어졌을 때 목표값 $$y$$ 의 조건부분포를 추정하므로 손실은 $$-\sum_i\log p(y^{(i)}\mid x^{(i)};\theta)$$ 가 된다(DL 식 5.63).

DL 5.5절은 경험분포와 모델 분포 사이의 KL 발산을 최소화해도 MLE 와 최적점이 같다고 설명한다. 같은 절은 NLL 로 된 손실을 모두 경험분포와 모델 분포 사이의 교차 엔트로피로 보고, MSE 도 그 하나라고 적는다. 이 글은 관행대로 분류 손실만 교차 엔트로피라 부른다.

## 2. 베르누이 가정과 이진 교차 엔트로피

이진 분류에서 목표값은 $$y_n\in\{0,1\}$$ 이고, 모델은 양성 확률 $$\mu_n=\sigma(z_n)$$ 을 출력한다. $$z_n$$ 은 시그모이드 직전의 로짓이다(PRML 은 $$a_n$$ 으로 적는다). 표본마다 베르누이 분포 $$\mu_n^{y_n}(1-\mu_n)^{1-y_n}$$ 을 두고 독립을 가정하면 우도는 곱이 된다(PRML 식 4.89). 음의 로그를 취하면 이진 교차 엔트로피가 나온다(PRML 식 4.90).

$$
E=-\sum_{n=1}^{N}\big\{y_n\ln\mu_n+(1-y_n)\ln(1-\mu_n)\big\}
$$

로지스틱 회귀 $$z_n=\mathbf{w}^{\top}\boldsymbol{\phi}_n$$($$\boldsymbol{\phi}_n$$ 은 표본 n 의 특징 벡터)에서 이 손실의 기울기는 다음과 같다(PRML 식 4.91).

$$
\nabla E(\mathbf{w})=\sum_{n=1}^{N}(\mu_n-y_n)\,\boldsymbol{\phi}_n
$$

$$\ln\mu_n$$ 을 $$z_n$$ 으로 미분하면 $$1-\mu_n$$, $$\ln(1-\mu_n)$$ 을 미분하면 $$-\mu_n$$ 이 되어 표본 하나의 기울기는 $$\partial E_n/\partial z_n=\mu_n-y_n$$ 이다. 시그모이드 도함수 $$\mu_n(1-\mu_n)$$ 이 로그 미분의 분모와 약분된 결과다.

## 3. 범주형 분포와 다중 클래스 교차 엔트로피

클래스가 K개이면 목표값을 one-hot 벡터 $$\mathbf{y}_n$$ 으로 쓰고, 모델은 로짓 벡터 $$\mathbf{z}_n$$ 을 소프트맥스에 넣어 확률 벡터 $$\boldsymbol{\mu}_n$$ 을 출력한다. 범주형 분포의 우도에 음의 로그를 취하면 다중 클래스 교차 엔트로피가 나온다(PRML 식 4.107, 4.108).

$$
E=-\sum_{n=1}^{N}\sum_{k=1}^{K}y_{nk}\ln\mu_{nk}
$$

one-hot 벡터에서 1 인 성분은 정답 클래스 하나뿐이다. 정답 클래스를 c 라 하면 표본 하나의 손실은 $$-\ln\mu_{n,c}$$ 이고, 소프트맥스 식을 대입하면 $$-z_{n,c}+\ln\sum_j e^{z_{n,j}}$$ 가 된다. 기울기는 이진 경우와 같은 오차 곱 형태다(PRML 식 4.109).

## 4. 정규분포 가정과 평균제곱오차

회귀에서는 목표값이 모델 출력 $$f(x_n;\mathbf{w})$$ 를 평균으로 하고 정밀도가 $$\beta$$ 인 정규분포를 따른다고 둔다(PRML 식 1.60). 독립 표본 N개의 로그우도는 다음과 같다(PRML 식 1.62).

$$
\ln p(\mathbf{y}\mid\mathbf{x},\mathbf{w},\beta)=-\frac{\beta}{2}\sum_{n=1}^{N}\{f(x_n;\mathbf{w})-y_n\}^2+\frac{N}{2}\ln\beta-\frac{N}{2}\ln(2\pi)
$$

$$\mathbf{w}$$ 에 대해서는 뒤의 두 항이 상수이고 양의 계수 $$\beta/2$$ 는 최대점을 바꾸지 않아 제곱오차 합의 최소화만 남는다. 이 등가에는 조건이 있다. 정밀도 $$\beta$$ 가 모든 표본에서 같은 상수여야 한다.

정밀도가 입력마다 다르면 제곱오차 항마다 $$\beta(x_n)$$ 가중치가 붙어 손실이 가중 제곱오차가 된다. 정밀도도 모델이 출력하면 $$-\frac{1}{2}\ln\beta(x_n)$$ 항이 모수에 따라 바뀌므로 이 항도 손실에 남는다. 이 문단은 PRML 식 1.62 를 이분산으로 바꿔 쓴 이 글의 정리다.

## 5. 라플라스 가정과 평균절대오차

잡음이 라플라스 분포를 따른다고 두자. 척도를 $$b$$ 라 하면(DL 식 3.26 은 $$\gamma$$ 로 적는다) 평균이 $$f(x_n;\mathbf{w})$$ 인 라플라스 밀도는 다음과 같다.

$$
p(y_n\mid x_n)=\frac{1}{2b}\exp\Big(-\frac{|y_n-f(x_n;\mathbf{w})|}{b}\Big)
$$

음의 로그우도는 $$\sum_n|y_n-f(x_n;\mathbf{w})|/b+N\ln(2b)$$ 이다. $$b$$ 를 상수로 두면 절대오차 합의 최소화와 같아진다. 이 유도는 4절과 같은 절차를 라플라스 분포에 적용한 이 글의 정리다.

DL 6.2.1.2절은 변분법으로 두 손실의 최적 함수를 구한다. 조건은 표본이 무한히 많고 함수 집합이 충분히 넓다는 것이다. 이때 MSE 를 최소화하는 함수는 $$y$$ 의 조건부 평균을, MAE 를 최소화하는 함수는 조건부 중앙값을 예측한다(DL 식 6.14~6.16). 예제는 값 7개 [1, 2, 2.5, 3, 3.5, 4, 30] 을 상수 하나로 맞춘다.

```text
mean 6.5714 MSE argmin 6.5714
median 3.0 MAE argmin 3.0
```

값 7개 중 30.0 하나가 MSE 해를 6.5714 로 끌어올린다. MAE 해는 중앙값 3.0 이다. 이 글은 원인을 NLL 증가 속도 차이로 본다. 잔차가 커질 때 정규분포 NLL 은 잔차의 제곱으로, 라플라스 NLL 은 잔차에 비례해 커진다.

## 6. 손실과 기울기: 시그모이드 출력에 MSE 를 쓰면

포화는 입력이 극단값으로 갈 때 함수가 평평해져 기울기가 0 에 가까워지는 현상이다. DL 6.2.2.2절은 이진 교차 엔트로피가 로짓 부호가 틀린 경우 포화하지 않고, MSE 는 정답 여부와 무관하게 시그모이드가 포화하면 함께 포화한다고 설명한다.

정답이 $$y=1$$ 일 때 로짓에 대한 교차 엔트로피의 기울기는 $$\mu-1$$ 이다. $$\frac{1}{2}(\mu-1)^2$$ 의 기울기는 $$(\mu-1)\mu(1-\mu)$$ 로, 시그모이드 도함수가 남는다. 아래 출력의 p 가 $$\mu$$ 다.

```text
z=-6 p=0.0025 dCE/dz=-0.9975 dMSE/dz=-0.0025
z=-2 p=0.1192 dCE/dz=-0.8808 dMSE/dz=-0.0925
z=+0 p=0.5000 dCE/dz=-0.5000 dMSE/dz=-0.1250
z=+2 p=0.8808 dCE/dz=-0.1192 dMSE/dz=-0.0125
```

$$z=-6$$(정답은 양성, 출력 확률 0.0025)에서 MSE 기울기 크기는 0.0025 로, 교차 엔트로피 0.9975 의 약 400분의 1 이다.

다음 예제는 로지스틱 회귀를 두 손실로 학습한다. 입력 2차원, 표본 1,000건의 합성 데이터에서 참 가중치는 [2, -1] 이고, 경사하강법(학습률 0.5)은 부호가 반대인 [-4, 4] 에서 시작한다. 정확도와 NLL 은 학습에 쓴 같은 1,000건에서 잰 값이고, 출력 w 의 세 번째 값은 절편이다.

```text
ce steps=200: |grad| step0=0.6989 step50=0.0340 w=[ 1.975 -0.949  0.021] acc=0.799 NLL=0.4337
mse steps=200: |grad| step0=0.0126 step50=0.0147 w=[-2.3    4.077  0.094] acc=0.269 NLL=3.2247
ce steps=2000: |grad| step0=0.6989 step50=0.0340 w=[ 1.983 -0.953  0.021] acc=0.799 NLL=0.4337
mse steps=2000: |grad| step0=0.0126 step50=0.0147 w=[ 1.944 -0.953  0.003] acc=0.799 NLL=0.4338
```

200단계 뒤 교차 엔트로피는 참 가중치 근처에 도달해 학습 데이터 정확도 0.799 를 낸다. MSE 는 아직 부호가 틀린 영역에 있어 0.269 다. 2,000단계에서는 MSE 도 0.799 에 도달한다. 첫 단계 기울기 노름의 비는 약 55배(0.6989/0.0126)로, 앞의 $$z=-6$$ 표본 하나에서 본 차이와 같은 방향이다. 이 비교는 출발점이 틀린 부호 쪽인 경우 하나만 다룬다.

## 7. 정규화와 MAP

모수 $$\theta$$ 에 사전분포 $$p(\theta)$$ 를 두고 사후분포 $$p(\theta\mid x)\propto p(x\mid\theta)p(\theta)$$ 를 최대화하는 방법이 MAP 추정이다. 분모 $$p(x)$$ 는 $$\theta$$ 와 무관해 빠진다(DL 식 5.79).

$$
\theta_{\text{MAP}}=\arg\max_{\theta}\ \log p(x\mid\theta)+\log p(\theta)
$$

PRML 1.2.5절은 다항식 회귀의 계수에 정규분포 사전분포를 둔다(식 1.65). 분산을 $$\tau^2$$ 이라 하면(PRML 은 정밀도 $$\alpha=1/\tau^2$$ 로 적는다) 사후분포의 음의 로그를 최소화하는 문제는 다음 식이 된다(PRML 식 1.67).

$$
\frac{\beta}{2}\sum_{n=1}^{N}\{f(x_n;\mathbf{w})-y_n\}^2+\frac{1}{2\tau^2}\mathbf{w}^{\top}\mathbf{w}
$$

PRML 은 이것이 정규화 계수 $$\lambda=1/(\beta\tau^2)$$ 인 정규화 제곱오차와 같다고 적는다. ESL 3.4.1절은 같은 값을 잡음 분산과 사전분포 분산의 비로 적는다. 신경망에서 이 항을 가중치 감쇠(weight decay)라 부른다(DL 5.6.1절).

L1 정규화는 라플라스 사전분포에 대응한다. DL 7.1.2절은 등방 라플라스 사전분포의 로그가 $$-\lambda\lVert\mathbf{w}\rVert_1$$ 에 상수를 더한 값이라고 적는다(DL 식 7.24, 원문은 계수를 $$\alpha$$ 로 적는다). ESL 3.4.3절은 계수 $$w_j$$ 에 대한 $$\sum_j|w_j|^q$$ 벌점(ESL 은 계수를 $$\beta_j$$ 로 적는다)을 로그 사전분포로 본다. q=1(라소)은 라플라스 사전분포, q=2(릿지)는 정규분포 사전분포에 대응한다.

예제는 계수 3개인 선형회귀에 잡음 분산 1, 사전분포 분산 0.25($$\lambda=4$$)를 두고, 릿지 닫힌해와 음의 로그사후분포를 수치 최적화한 MAP 해를 비교한다.

```text
OLS   [ 1.1447  0.6475 -2.1203]
ridge [ 1.0413  0.6177 -1.9864]
MAP   [ 1.0413  0.6177 -1.9864]
```

두 해는 소수 넷째 자리까지 같고, 세 계수 모두 최소제곱해(OLS)보다 절대값이 작다.

## 8. 클래스 불균형: 가중 교차 엔트로피와 focal loss

Lin et al.(2017)은 one-stage 객체 검출기의 학습에서 전경과 배경의 비율이 1:1000 수준으로 치우친 상황을 다룬다(3절). 이 논문은 정답 클래스 확률을 $$p_t$$ 로 두고 이진 교차 엔트로피를 $$\text{CE}(p_t)=-\log p_t$$ 라 쓴다(식 1, 2). 같은 3절은 쉬운 표본($$p_t\gg0.5$$)의 작은 손실도 수가 많으면 합이 소수 클래스를 압도한다고 적는다.

첫 번째 대책은 클래스 가중치를 곱하는 α-균형 교차 엔트로피다(식 3). Lin et al. 3.1절은 클래스 1(전경)에 $$\alpha$$, 클래스 -1 에 $$1-\alpha$$ 를 주고 이를 $$\alpha_t$$ 로 묶어 쓴다. 이 글에서 $$\alpha$$ 는 이 가중치 뜻으로만 쓴다.

$$
\text{CE}(p_t)=-\alpha_t\log p_t
$$

3.2절은 $$\alpha$$ 가 쉬운 표본과 어려운 표본을 구분하지 않는다고 보고 조절 인자 $$(1-p_t)^{\gamma}$$ 를 곱한 focal loss 를 제안한다(식 4, 5).

$$
\text{FL}(p_t)=-\alpha_t(1-p_t)^{\gamma}\log p_t
$$

$$\gamma=0$$ 이면 교차 엔트로피와 같다. 논문 3.2절은 $$\gamma=2$$ 에서 손실이 교차 엔트로피 대비 $$p_t=0.9$$ 는 100배, $$p_t\approx0.968$$ 은 1000배 작아지고, $$p_t\le0.5$$ 는 최대 4배만 줄어든다고 적는다. 예제로 다시 계산한 비율($$\alpha_t$$ 제외)은 다음과 같다.

```text
pt=0.5 CE=0.6931 FL=0.173287 CE/FL=4.0
pt=0.9 CE=0.1054 FL=0.001054 CE/FL=100.0
pt=0.968 CE=0.0325 FL=0.000033 CE/FL=976.6
```

Lin et al. 표 1(b)는 COCO minival 에서 ResNet-50-FPN 기반 RetinaNet 의 AP 를 γ 별로 비교한다. 아래 네 행은 표 1(b) 7개 행 중 4개이고, γ=0 행이 α-균형 교차 엔트로피다.

| γ | α | AP |
|---|---|---|
| 0 | 0.75 | 31.1 |
| 1.0 | 0.25 | 33.7 |
| 2.0 | 0.25 | 34.0 |
| 5.0 | 0.25 | 32.2 |

표 1 설명은 α-균형 교차 엔트로피의 최고값 31.1 과 focal loss 의 차이를 2.9 AP 이득으로 적는다. 논문 4.1절은 $$\alpha$$ 를 희소 클래스(전경)의 가중치로 부르고, $$\gamma$$ 를 키울 때 $$\alpha$$ 를 조금 줄여야 하며 $$\gamma=2$$ 에서는 $$\alpha=0.25$$ 가 가장 좋았다고 적는다.

가중치나 조절 인자를 넣은 손실은 1절의 NLL 과 다른 목적함수다. 이 글은 이렇게 학습한 모델의 출력이 원래 클래스 비율에서의 $$p(y\mid x)$$ 추정값과 어긋날 수 있다고 본다. 출력 확률을 값 그대로 쓴다면 [앞 글](/questions/st-01-probability-distributions-model-outputs/) 6절의 보정 점검을 다시 해야 한다. 평가 지표는 [분류 모델 평가 지표의 통계](/questions/st-03-classification-metrics-statistics/)에서 다룬다.

## 9. 통계적 배경: 최대우도추정량의 성질

일치성(consistency)은 표본 수가 늘수록 추정값이 참 모수로 수렴하는 성질이다. DL 5.5.2절은 두 조건 아래 최대우도추정량이 일치성을 가진다고 적는다. 참 분포가 모델 분포 집합 안에 있어야 하고, 참 분포가 모수값 하나에만 대응해야 한다. 같은 절은 표본 수가 클 때 Cramér-Rao 하한에 따라 최대우도추정량보다 평균제곱오차가 작은 일치 추정량이 없다고 적는다.

이 글은 첫 조건이 깨지면, 예를 들어 잡음이 정규분포가 아니면 MSE 의 최대우도 근거도 약해진다고 본다. DL 5.5.2절은 표본이 적어 과적합이 생기면 가중치 감쇠 같은 정규화로 분산이 작은 편향 추정량을 쓴다고 적는다. 편향과 분산의 교환은 [편향-분산 트레이드오프와 과적합](/questions/st-05-bias-variance-tradeoff-overfitting/)에서 다룬다.

## 10. 예제 코드

실행 환경은 Python 3.14, NumPy 2.3.5, SciPy 1.17.1 이다. 5~8절 출력이 이 코드에서 나왔다.

```python
import numpy as np
from scipy.optimize import minimize

def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))

# 6절: 로짓에 대한 기울기 (y=1)
for z in [-6.0, -2.0, 0.0, 2.0]:
    p = sigmoid(z)
    print(f"z={z:+.0f} p={p:.4f} dCE/dz={p-1:+.4f} dMSE/dz={(p-1)*p*(1-p):+.4f}")

# 6절: 경사하강법, CE 와 MSE
rng = np.random.default_rng(0)
n = 1000
X = rng.normal(size=(n, 2))
y = (rng.random(n) < sigmoid(X @ np.array([2.0, -1.0]))).astype(float)
Xb = np.hstack([X, np.ones((n, 1))])

def train(loss, w0, lr=0.5, steps=200):
    w, norms = w0.copy(), []
    for _ in range(steps):
        p = sigmoid(Xb @ w)
        r = (p - y) if loss == "ce" else (p - y) * p * (1 - p)
        g = Xb.T @ r / n
        norms.append(np.linalg.norm(g))
        w -= lr * g
    p = sigmoid(Xb @ w)
    nll = -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))
    return w, norms, ((p >= 0.5) == y).mean(), nll

w0 = np.array([-4.0, 4.0, 0.0])
for steps in [200, 2000]:
    for loss in ["ce", "mse"]:
        w, norms, acc, nll = train(loss, w0, steps=steps)
        print(f"{loss} steps={steps}: |grad| step0={norms[0]:.4f} step50={norms[50]:.4f} "
              f"w={np.round(w, 3)} acc={acc:.3f} NLL={nll:.4f}")

# 5절: MSE 는 평균, MAE 는 중앙값
d = np.array([1.0, 2.0, 2.5, 3.0, 3.5, 4.0, 30.0])
c = np.linspace(0, 35, 350001)
print("mean", round(d.mean(), 4), "MSE argmin",
      round(c[np.argmin(((d[:, None] - c) ** 2).mean(0))], 4))
print("median", np.median(d), "MAE argmin",
      round(c[np.argmin(np.abs(d[:, None] - c).mean(0))], 4))

# 8절: focal loss (gamma=2) 와 CE 의 비
for pt in [0.5, 0.9, 0.968]:
    ce = -np.log(pt); fl = (1 - pt) ** 2 * ce
    print(f"pt={pt} CE={ce:.4f} FL={fl:.6f} CE/FL={ce/fl:.1f}")

# 7절: 릿지 = 정규분포 사전분포의 MAP (lambda = noise var / prior var)
Xr = rng.normal(size=(50, 3))
yr = Xr @ np.array([1.0, 0.5, -2.0]) + rng.normal(0, 1.0, 50)
s2, t2 = 1.0, 0.25
w_ridge = np.linalg.solve(Xr.T @ Xr + (s2 / t2) * np.eye(3), Xr.T @ yr)
nlp = lambda w: ((yr - Xr @ w) ** 2).sum() / (2 * s2) + (w ** 2).sum() / (2 * t2)
print("OLS  ", np.round(np.linalg.lstsq(Xr, yr, rcond=None)[0], 4))
print("ridge", np.round(w_ridge, 4))
print("MAP  ", np.round(minimize(nlp, np.zeros(3)).x, 4))
```

## AI와 사람의 역할

AI 에이전트는 PRML, DL, ESL 공개본과 Lin et al.(2017) PDF 에서 해당 절의 식과 문장을 추출했고, 예제 코드를 seed 고정으로 실행해 출력을 옮겼다.

사람은 식 전개를 확인하고, 이 글의 정리로 표시한 4절, 5절, 8절, 9절의 해석을 따로 검토한다. 데이터가 어느 분포 가정에 맞는지, 불균형에 어떤 손실을 쓸지는 잔차 분포와 오판 비용을 보고 사람이 정한다.

## 참고 자료

- Bishop, C. M. (2006). Pattern Recognition and Machine Learning. Springer. 1.2.5절(식 1.60~1.67), 4.3.2절(식 4.89~4.91), 4.3.4절(식 4.107~4.109). https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf
- Goodfellow, I., Bengio, Y., & Courville, A. (2016). Deep Learning. MIT Press. 3.9.4절(식 3.26), 5.5절(식 5.56~5.66), 5.5.2절, 5.6.1절(식 5.79), 6.2.1.2절(식 6.14~6.16), 6.2.2.2절, 7.1.2절(식 7.24). https://www.deeplearningbook.org/
- Hastie, T., Tibshirani, R., & Friedman, J. (2009). The Elements of Statistical Learning (2nd ed., 12th printing). Springer. 3.4.1절, 3.4.3절(식 3.53). https://hastie.su.domains/ElemStatLearn/
- Lin, T.-Y., Goyal, P., Girshick, R., He, K., & Dollár, P. (2017). Focal Loss for Dense Object Detection. ICCV 2017. arXiv:1708.02002. 3절(식 1~5), 4.1절, 표 1. https://arxiv.org/abs/1708.02002
