---
layout: post
title: "확률분포와 AI 모델 출력 (베르누이, 범주형 분포, 정규분포, 소프트맥스)"
subtitle: "분류 모델의 시그모이드와 소프트맥스 출력을 확률분포의 모수로 읽고, 로짓과 온도, 보정(calibration)과 온도 스케일링까지 정리한다"
categories: [questions]
tags: [statistics, probability-distribution, bernoulli, categorical-distribution, gaussian, softmax, sigmoid, logit, temperature-scaling, calibration, ece]
toc: true
mermaid: false
math: true
status: published
date: 2026-12-10 23:54:23 +09:00
---

이 글은 AI 모델의 출력을 확률분포로 읽는 방법을 정리한 스터디 노트다. 분류 모델의 시그모이드와 소프트맥스, 회귀 모델의 정규분포 가정, 로짓과 온도, 출력 확률의 보정 순서로 다룬다. 근거는 Bishop 의 「Pattern Recognition and Machine Learning」(이하 PRML), Guo et al.(2017) 원논문, scikit-learn 공식 문서다. 예제 출력은 모두 아래 코드를 seed 고정으로 실행한 결과다.

## 1. 모델 출력을 확률분포로 읽는 이유

지도학습 모델은 입력 $$x$$ 에 대해 목표값 $$y$$ 를 예측한다. 확률적 관점에서는 모델이 값 하나가 아니라 조건부분포 $$p(y\mid x)$$ 를 추정한다고 본다. PRML 1.5절의 결정 이론은 이 분포를 먼저 구하고, 판정은 그 다음 단계에서 손실에 맞춰 내리는 구조로 설명한다.

이 관점에서 신경망의 마지막 층은 분포의 모수를 출력한다. 어떤 분포를 쓰는지는 $$y$$ 의 형태가 정한다.

| 목표값 $$y$$ 의 형태 | 분포 | 모델이 출력하는 모수 | 출력 층 |
|---|---|---|---|
| 0 또는 1 (이진 분류) | 베르누이 분포 | 양성 확률 $$\mu$$ | 시그모이드 |
| K개 중 하나 (다중 분류) | 범주형 분포 | 클래스별 확률 벡터 | 소프트맥스 |
| 실수 (회귀) | 정규분포 | 평균 $$\mu$$ (필요하면 분산 $$\sigma^2$$) | 선형 출력 |

이렇게 읽으면 두 가지를 설명할 수 있다. 첫째, 출력 층 함수의 형태다. 둘째, 학습에 쓰는 손실 함수가 그 분포의 음의 로그우도라는 점이다. 둘째 내용은 다음 글에서 다룬다.

## 2. 이진 분류: 시그모이드와 베르누이 분포

베르누이 분포는 값이 0 또는 1 인 확률변수의 분포다(PRML 2.1절).

$$
\text{Bern}(y\mid\mu)=\mu^{y}(1-\mu)^{1-y},\qquad y\in\{0,1\}
$$

모델은 $$\mu=p(y=1\mid x)$$ 를 출력해야 하므로 출력은 0 과 1 사이여야 한다. 신경망의 마지막 선형 층이 내는 실수 $$a$$ 를 이 구간으로 옮기는 함수가 로지스틱 시그모이드다.

$$
\sigma(a)=\frac{1}{1+e^{-a}}
$$

시그모이드의 역함수는 로짓(logit), 즉 로그 오즈다.

$$
a=\ln\frac{\mu}{1-\mu}
$$

따라서 시그모이드 직전 값 $$a$$ 는 양성 대 음성의 로그 오즈를 뜻한다. $$a=0$$ 이면 확률 0.5, $$a=2$$ 이면 확률 0.8808 이다(7절 코드 출력). PRML 4.3.2절의 로지스틱 회귀는 이 로그 오즈를 입력의 선형 함수로 둔 모델이다.

## 3. 다중 분류: 소프트맥스와 범주형 분포

클래스가 K개면 목표값을 one-hot 벡터 $$\mathbf{y}$$ 로 쓰고 범주형 분포를 둔다(PRML 2.2절).

$$
p(\mathbf{y}\mid\boldsymbol{\mu})=\prod_{k=1}^{K}\mu_k^{y_k},\qquad \sum_{k}\mu_k=1,\ \mu_k\ge0
$$

모델은 K개의 실수 $$z_1,\dots,z_K$$ (로짓)를 내고, 소프트맥스가 이를 합이 1 인 확률 벡터로 바꾼다(PRML 4.3.4절).

$$
\text{softmax}(\mathbf{z})_k=\frac{e^{z_k}}{\sum_{j=1}^{K}e^{z_j}}
$$

소프트맥스에는 계산과 해석에 필요한 성질이 두 가지 있다.

첫째, 모든 로짓에 같은 상수 $$c$$ 를 더해도 결과가 같다. 분자와 분모에 $$e^{c}$$ 가 똑같이 곱해지기 때문이다. 구현에서는 최대 로짓을 빼서 지수 함수의 오버플로를 막는다. 같은 이유로 로짓의 절대값은 의미가 없고 차이만 의미가 있다. 두 클래스의 로짓 차 $$z_i-z_j$$ 는 두 클래스 확률비의 로그 $$\ln(\mu_i/\mu_j)$$ 다.

둘째, K=2 이면 소프트맥스는 시그모이드와 같다.

$$
\frac{e^{z_1}}{e^{z_1}+e^{z_2}}=\frac{1}{1+e^{-(z_1-z_2)}}=\sigma(z_1-z_2)
$$

7절 코드에서 `softmax([2, 0])` 의 첫 성분과 `sigmoid(2)` 는 모두 0.8808 로 출력된다. 이진 분류의 시그모이드-베르누이는 다중 분류의 소프트맥스-범주형 분포에서 K=2 인 경우다.

## 4. 회귀 출력과 정규분포 가정

회귀 모델의 출력 $$f(x)$$ 도 분포로 읽을 수 있다. PRML 1.2.5절과 3.1.1절은 목표값을 결정론적 함수와 가우스 잡음의 합으로 둔다.

$$
y=f(x)+\varepsilon,\qquad \varepsilon\sim\mathcal{N}(0,\sigma^2)
\quad\Longrightarrow\quad
p(y\mid x)=\mathcal{N}\big(y\mid f(x),\sigma^2\big)
$$

이 가정 아래 모델 출력 $$f(x)$$ 는 정규분포의 평균이다. $$\sigma^2$$ 를 상수로 두고 로그우도를 최대화하면 제곱오차 합을 최소화하는 문제와 같아진다. 평균제곱오차(MSE) 손실은 정규분포 잡음 가정을 전제로 한다.

이 가정에서 확인할 점이 두 가지다. 첫째, 출력이 평균 하나뿐이면 모델 출력에 예측 불확실성 값이 없다. 입력마다 잡음 크기가 다르면 분산도 입력의 함수로 출력해야 한다. PRML 5.6절의 혼합 밀도 네트워크는 평균과 분산, 혼합 계수를 모두 신경망 출력으로 두는 예다. 둘째, 잔차 분포가 정규분포에서 크게 벗어나면(이상치가 많거나 치우친 경우) 제곱오차 손실의 전제가 맞지 않는다. 회귀 모델을 평가할 때 잔차 히스토그램과 Q-Q 플롯을 보는 이유다.

## 5. 로짓과 온도

소프트맥스에 양수 $$T$$ 를 넣은 형태를 온도(temperature) 소프트맥스라 한다.

$$
\text{softmax}(\mathbf{z}/T)_k=\frac{e^{z_k/T}}{\sum_{j}e^{z_j/T}}
$$

$$T>1$$ 이면 로짓 차이가 줄어 분포가 평평해진다. $$T<1$$ 이면 차이가 커져 최대 클래스로 몰린다. $$T\to\infty$$ 이면 균등분포 $$1/K$$ 로, $$T\to0$$ 이면 최대 클래스에 확률 1 이 몰린다(Guo et al. 2017, 4.2절). 모든 로짓을 같은 양수로 나누므로 클래스 순서는 바뀌지 않는다. 따라서 최대 확률 클래스, 즉 예측 레이블도 바뀌지 않는다.

Hinton, Vinyals & Dean(2015)은 지식 증류에서 교사 모델의 소프트맥스에 높은 온도를 써 클래스 사이의 상대 확률 정보를 학생 모델에 전달했다. 이 글에서는 같은 식을 출력 확률의 보정에 쓰는 경우를 6~7절에서 다룬다.

로짓 벡터 [2.0, 1.0, 0.1] 에 온도를 바꿔 적용한 결과는 다음과 같다(7절 코드의 첫 부분 출력). 엔트로피는 자연로그 기준이고, 3클래스 균등분포의 최대값은 $$\ln3\approx1.0986$$ 이다.

| 온도 T | 클래스 확률 | 엔트로피 |
|---|---|---|
| 0.5 | [0.8638, 0.1169, 0.0193] | 0.4537 |
| 1.0 | [0.6590, 0.2424, 0.0986] | 0.8467 |
| 2.0 | [0.5017, 0.3043, 0.1940] | 1.0262 |
| 5.0 | [0.3996, 0.3272, 0.2733] | 1.0866 |

## 6. 보정(calibration)

모델이 「이 영상이 고양이일 확률 0.8」이라고 출력할 때, 그런 예측 100건 중 실제로 80건 정도가 맞으면 모델이 보정되어 있다고 한다. Guo et al.(2017) 2절의 정의는 다음과 같다. $$\hat{Y}$$ 는 예측 클래스, $$\hat{P}$$ 는 그 예측의 신뢰도(최대 소프트맥스 확률)다.

$$
P\big(\hat{Y}=Y\mid\hat{P}=p\big)=p,\qquad \forall p\in[0,1]
$$

### 6-1. 신뢰도 다이어그램

신뢰도 다이어그램(reliability diagram)은 예측을 신뢰도 구간(bin) M개로 나누고, 구간마다 평균 신뢰도와 실제 정확도를 비교한 그림이다. 완벽히 보정된 모델은 대각선 위에 놓인다. 대각선보다 아래면 과신(overconfidence), 위면 과소신뢰다. scikit-learn 은 이진 분류용으로 `calibration_curve` 와 `CalibrationDisplay` 를 제공한다. Guo et al.(2017)은 이 그림이 구간별 표본 수를 보여 주지 않는다는 한계를 지적한다. 그래서 신뢰도 히스토그램을 함께 그린다.

### 6-2. ECE

ECE(Expected Calibration Error)는 Naeini et al.(2015)이 제안한 요약 지표다. Guo et al.(2017)의 식 (3)은 다음과 같다.

$$
\text{ECE}=\sum_{m=1}^{M}\frac{|B_m|}{n}\,\big|\text{acc}(B_m)-\text{conf}(B_m)\big|
$$

$$B_m$$ 은 m번째 구간에 든 예측 집합, $$n$$ 은 전체 표본 수다. 구간별 정확도와 평균 신뢰도의 차이를 표본 비율로 가중 평균한다. 값이 0 이면 구간 단위로 완벽히 보정된 상태다. ECE 는 구간 수 M 에 따라 값이 달라지므로 비교할 때 M 을 함께 적는다. Guo et al.(2017)은 M=15 를 썼다.

### 6-3. 현대 신경망의 과신

Guo et al.(2017)은 CIFAR-100 에서 5층 LeNet 과 110층 ResNet 을 비교했다(그림 1). ResNet 의 오류율은 30.6% 로 LeNet 의 44.9% 보다 낮다. 그러나 LeNet 의 평균 신뢰도는 정확도와 거의 같고, ResNet 의 평균 신뢰도는 정확도보다 높다(그림 1 상단의 신뢰도 히스토그램). 같은 논문 그림 2는 네트워크 깊이와 폭을 늘리거나, 배치 정규화를 쓰거나, 가중치 감쇠를 줄이면 ECE 가 커지는 경향을 보고한다.

### 6-4. 온도 스케일링

Guo et al.(2017)이 제안한 온도 스케일링은 Platt 스케일링을 다중 클래스로 확장한 방법 중 가장 단순한 형태다. 학습이 끝난 모델의 로짓을 하나의 스칼라 $$T$$ 로 나눈다.

$$
\hat{q}_i=\max_k\ \text{softmax}(\mathbf{z}_i/T)_k
$$

$$T$$ 는 학습에 쓰지 않은 검증셋에서 음의 로그우도(NLL)를 최소화하도록 정한다. 5절에서 본 것처럼 $$T$$ 는 예측 레이블을 바꾸지 않으므로 정확도는 그대로다. 논문 표 1에서 CIFAR-100 ResNet-110 의 ECE(M=15)는 보정 전 16.53%, 온도 스케일링 후 1.26% 다.

scikit-learn 1.9.1 문서의 `CalibratedClassifierCV` 는 `method="sigmoid"`(Platt), `"isotonic"`, `"temperature"` 를 제공한다. 문서 설명에 따르면 sigmoid 와 temperature 는 단조 변환이라 순위를 보존한다. isotonic 은 동점을 만들어 AUC 가 바뀔 수 있고, 표본이 적으면 과적합할 수 있다.

## 7. 예제: 과신 모델과 온도 스케일링

실제 모델 대신 과신 상황을 통제해서 만든 시뮬레이션이다. 10클래스 문제에서 참 로짓 $$\mathbf{z}$$ 를 정규분포로 뽑고, 정답 레이블을 $$\text{softmax}(\mathbf{z})$$ 에서 표본추출한다. 모델 로짓은 참 로짓의 2.5배로 둔다. 즉 이 모델은 순위는 맞고 확률만 과장된 모델이다. 앞 10,000건을 검증셋, 뒤 10,000건을 평가셋으로 쓴다. 실행 환경은 Python 3.14, SciPy 1.17.1, NumPy 2.3.5 다.

```python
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
```

실행 결과는 다음과 같다.

```text
T=0.5 [0.8638 0.1169 0.0193] entropy 0.4537
T=1.0 [0.659  0.2424 0.0986] entropy 0.8467
T=2.0 [0.5017 0.3043 0.194 ] entropy 1.0262
T=5.0 [0.3996 0.3272 0.2733] entropy 1.0866
sigmoid(2.0) 0.8808 softmax([2,0]) [0.8808 0.1192]
fitted T 2.451
before: ECE=0.2833 acc=0.4404 meanconf=0.7237 NLL=2.1705
after : ECE=0.0075 acc=0.4404 meanconf=0.4441 NLL=1.6097
```

검증셋 NLL 로 찾은 온도는 2.451 로, 시뮬레이션에 넣은 과장 배율 2.5 에 가깝다. 평가셋에서 정확도는 보정 전후 모두 0.4404 다. 평균 신뢰도는 0.7237 에서 0.4441 로 내려가 정확도에 가까워졌다. ECE 는 0.2833 에서 0.0075 로, NLL 은 2.1705 에서 1.6097 로 줄었다.

이 예제는 과신이 로짓 전체에 같은 배율로 걸린 경우다. 이 구조에서는 매개변수 하나인 온도 스케일링이 원래 분포를 거의 복원한다. 실제 모델의 왜곡은 클래스나 신뢰도 구간마다 다를 수 있다. 그 경우 벡터 스케일링, 행렬 스케일링, isotonic 회귀 같은 더 유연한 방법을 검토한다. Guo et al.(2017) 초록은 온도 스케일링이 실험한 데이터셋 대부분에서 효과적이었다고 적는다. 표 1에는 예외도 있다. CIFAR-10 ResNet 110 에서는 히스토그램 binning 의 ECE 0.58% 가 온도 스케일링의 0.83% 보다 낮다.

## 8. 보정을 확인해야 하는 경우

출력 확률을 순위로만 쓰면 보정은 결과에 영향을 주지 않는다. 상위 k개 선택이나 ROC-AUC 는 단조 변환에 불변이다. 출력 확률을 값 그대로 쓰는 경우에는 보정이 결과를 바꾼다. Guo et al.(2017) 1절은 다음 사례를 든다. 자율주행에서 검출 신뢰도가 낮으면 다른 센서 쪽에 더 의존한다. 의료 진단에서 신뢰도가 낮으면 판정을 의사에게 넘긴다. 확률을 다른 확률 모델과 결합하는 경우(음성 인식의 언어 모델 결합 등)도 있다.

이런 시스템에서 「신뢰도 0.9 미만은 사람이 검토」 같은 규칙을 둔다면 0.9 가 실제 정확도 90% 를 뜻하는지 먼저 확인해야 한다. 신뢰도 다이어그램, ECE, 보정에 쓴 검증셋의 크기와 출처를 함께 적는다.

온도 탐색과 ECE 계산은 7절 코드처럼 검증셋만 있으면 자동으로 끝난다. 남는 결정은 세 가지다. 보정용 검증셋을 운영 데이터와 같은 분포에서 확보했는가, 신뢰도 임계값을 어디에 둘 것인가, 자동 처리와 사람 검토 중 어느 쪽의 오판 비용이 큰가. 코드는 이 값들을 입력으로 받을 뿐 정하지 않는다.

다음 글에서는 이 글의 분포 가정에서 최대우도추정을 거쳐 교차엔트로피와 평균제곱오차 손실이 유도되는 과정을 다룬다.

## 참고 자료

- Bishop, C. M. (2006). Pattern Recognition and Machine Learning. Springer. 1.2.5절, 1.5절, 2.1절, 2.2절, 3.1.1절, 4.3.2절, 4.3.4절, 5.6절
- Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017). On Calibration of Modern Neural Networks. Proceedings of ICML 2017. arXiv:1706.04599. 그림 1, 그림 2, 식 (3), 4.2절, 표 1
- Naeini, M. P., Cooper, G. F., & Hauskrecht, M. (2015). Obtaining Well Calibrated Probabilities Using Bayesian Binning. Proceedings of AAAI 2015.
- Hinton, G., Vinyals, O., & Dean, J. (2015). Distilling the Knowledge in a Neural Network. arXiv:1503.02531.
- Platt, J. (1999). Probabilistic Outputs for Support Vector Machines and Comparisons to Regularized Likelihood Methods. Advances in Large Margin Classifiers, MIT Press.
- scikit-learn 문서. 1.16 Probability calibration. https://scikit-learn.org/stable/modules/calibration.html
- SciPy 문서. `scipy.special.softmax`, `scipy.special.log_softmax`, `scipy.optimize.minimize_scalar`. https://docs.scipy.org/doc/scipy/reference/
