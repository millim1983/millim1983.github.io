---
layout: post
title: "분류 모델 비교의 가설검정 (McNemar 검정, 짝지은 부트스트랩, 5x2cv, 다중 비교 보정, Friedman 검정)"
subtitle: "같은 검사셋에서 두 분류기를 비교할 때의 짝지은 구조, McNemar 정확 검정과 연속성 보정, 짝지은 부트스트랩 신뢰구간, 5x2cv 검정의 가정, Bonferroni와 Holm 보정, Friedman 검정과 사후검정을 합성 데이터 실행 결과와 함께 정리한다"
categories: [questions]
tags: [statistics, hypothesis-testing, mcnemar-test, paired-bootstrap, 5x2cv, multiple-comparisons, bonferroni, holm, friedman-test, effect-size]
toc: true
mermaid: false
math: true
status: published
date: 2026-12-19 14:47:54 +09:00
---

이 글은 분류 모델 두 개 이상의 정확도 차이를 가설검정으로 판단하는 방법을 정리한 스터디 노트다. [분류 모델 평가 지표의 통계](/questions/st-03-classification-metrics-statistics/)는 분류기 하나의 지표에 신뢰구간을 붙였다. 이 글은 분류기 사이의 차이를 다룬다. 근거는 Dietterich(1998) 사전 공개본, Demsar(2006), 미국통계학회(ASA)의 2016년 p값 성명 보도자료, SciPy 와 statsmodels 문서다. 예제 출력은 모두 8절 코드를 seed 고정으로 실행한 결과다.

이 글에서 분류기는 학습이 끝난 모델을, 학습 알고리즘은 학습 데이터를 받아 분류기를 만드는 절차를 뜻한다. 검사셋 표본 수는 $$n$$, 비교하는 분류기 또는 학습 알고리즘 수는 $$k$$, 데이터셋 수는 $$N$$, 한 번에 검정하는 가설 수는 $$m$$, 유의수준은 $$\alpha$$ 다.

## 1. 같은 검사셋이 만드는 짝지은 구조

Dietterich(1998) 1절은 비교 실험에서 통제할 변동 원인을 네 가지로 든다. 검사 데이터 선택, 학습 데이터 선택, 학습 알고리즘 내부의 무작위성, 무작위 분류 오류(라벨 잡음)다.

두 분류기 A, B 를 같은 검사셋으로 평가하면 표본마다 정오 결과가 쌍으로 생긴다. Dietterich 3.1절은 이를 네 가지로 센다. A, B 모두 틀린 수 $$n_{00}$$, A 만 틀린 수 $$n_{01}$$, B 만 틀린 수 $$n_{10}$$, 둘 다 맞힌 수 $$n_{11}$$ 이다. B 의 정확도에서 A 의 정확도를 빼면 $$(n_{01}-n_{10})/n$$ 이므로 정확도 차이는 불일치 수 두 개로 정해진다(이 글의 정리).

Dietterich 3.2절은 두 비율의 차이 검정이 두 오류율을 독립으로 가정한다는 점을 문제로 든다. 두 오류율은 같은 검사셋에서 쟀으므로 독립이 아니다. 같은 절은 불일치 수에 기초한 표준오차 $$\sqrt{n_{01}+n_{10}}/n$$ 을 대안으로 적는다.

예제는 scikit-learn `make_classification` 으로 만든 합성 이진 분류 데이터(특징 20개, `flip_y=0.03`) 23,000건이다. 3,000건으로 학습 알고리즘 6종(로지스틱 회귀 LR, 가우시안 나이브 베이즈 NB, 15-최근접 이웃 KNN, 깊이 5 결정 트리 DT, 그래디언트 부스팅 GB, 랜덤 포레스트 RF)의 분류기를 학습하고 20,000건을 검사 풀로 둔다. A 는 GB 분류기, B 는 RF 분류기이고, 검사셋은 검사 풀의 앞 2,000건이다.

```text
[2] McNemar, A=GB, B=RF, n=2000
  n00=214 n01=87 n10=48 n11=1651  discordant=135
  acc_A=0.8495 acc_B=0.8690 diff(B-A)=0.0195
[3] standard error of diff(B-A)
  independent-samples formula se=0.01099
  paired (per-example difference) se=0.00579  ratio=1.90
  agreement rate=0.9325
```

A, B 의 오류율을 $$e_A$$, $$e_B$$ 라 하면 독립 가정 표준오차는 $$\sqrt{e_A(1-e_A)/n+e_B(1-e_B)/n}$$ 이다. 그 값 0.01099 는 표본별 차이로 계산한 표준오차 0.00579 의 1.90배다.

## 2. McNemar 검정

Dietterich 3.1절은 귀무가설에서 $$n_{01}$$ 과 $$n_{10}$$ 의 기대값이 같다는 점을 이용한다. 다음 통계량은 근사적으로 자유도 1 인 카이제곱 분포를 따른다.

$$
\chi^2=\frac{(|n_{01}-n_{10}|-1)^2}{n_{01}+n_{10}}
$$

분자의 -1 이 연속성 보정이고, 논문은 통계량이 이산인데 카이제곱 분포는 연속이라는 점을 이유로 든다. 기각 기준은 $$\chi^2_{1,0.95}=3.841459$$ 다.

statsmodels 의 `mcnemar` 함수는 `exact=True` 가 기본값이고 이때 이항분포를 쓴다. `exact=False` 이면 카이제곱 분포를 쓰고, `correction=True` 가 연속성 보정이다. 정확 검정은 불일치 표본 $$n_{01}+n_{10}$$ 건 중 A 만 틀린 수가 성공 확률 0.5 인 이항분포를 따른다고 보고, 작은 쪽 꼬리 확률의 2배를 p값으로 쓴다(1 을 넘으면 1, 이 글의 정리).

$$
p=\min\left(1,\;2\sum_{i=0}^{\min(n_{01},n_{10})}\binom{n_{01}+n_{10}}{i}0.5^{\,n_{01}+n_{10}}\right)
$$

```text
  exact binomial     p=0.0010  (scipy binomtest p=0.0010)
  chi2 corrected     stat=10.6963 p=0.0011  (manual stat=10.6963)
  chi2 uncorrected   stat=11.2667 p=0.0008
```

Dietterich 3.1절은 이 검정의 한계를 두 가지 적는다. 첫째, 학습 데이터 선택과 학습 알고리즘 내부 무작위성에서 오는 변동을 직접 재지 않는다. 둘째, 전체 데이터보다 작은 학습 데이터로 만든 분류기를 비교한다. 위 p값의 대상은 학습 데이터 3,000건으로 만든 분류기 두 개이고, 학습 알고리즘 GB 와 RF 의 우열이 아니다.

## 3. 짝지은 부트스트랩 신뢰구간

McNemar 검정의 귀무가설은 두 분류기의 오류율이 같다는 것이고, 차이의 크기는 신뢰구간으로 본다. SciPy `bootstrap` 문서의 절차는 표본을 원래 크기만큼 복원추출하고, 재표본마다 통계량을 계산하고, 그 분포에서 구간을 정하는 것이다. 같은 문서에서 `paired=True` 는 모든 배열에 같은 재표본 인덱스를 적용한다. 예제의 재표본 수는 문서 기본값 9,999회다.

짝지은 부트스트랩은 검사 표본 하나를 뽑을 때 두 분류기의 정오 결과를 함께 뽑는다. `paired=False` 는 두 정오 배열을 따로 뽑으므로 두 분류기가 같은 표본에서 함께 맞히고 틀리는 상관이 사라진다(이 글의 정리).

| 재표본 방식 | 95% 신뢰구간 | 폭 | 부트스트랩 표준오차 |
|---|---|---|---|
| 짝지음 | [0.0085, 0.0310] | 0.0225 | 0.00577 |
| 따로 | [-0.0015, 0.0415] | 0.0430 | 0.01085 |

percentile 과 BCa 는 두 방식 모두 소수 넷째 자리까지 같은 구간을 냈다. 짝지은 구간은 0 을 포함하지 않고, 따로 뽑은 구간은 0 을 포함한다. 두 부트스트랩 표준오차는 1절의 두 표준오차 0.00579, 0.01099 와 가깝다. 이 구간이 반영하는 변동은 검사 표본 추출뿐이다(이 글의 정리).

## 4. 재표본 검정과 5x2cv

Dietterich 는 다섯 검정을 비교했다. 표는 논문 초록의 결론 중 제1종 오류 평가다.

| 검정 | 논문 초록의 제1종 오류 평가 |
|---|---|
| 두 비율의 차이 검정 | 일부 상황에서 높음, 쓰지 말 것 |
| 무작위 분할 반복 짝지은 t 검정 | 일부 상황에서 높음, 쓰지 말 것 |
| 10겹 교차검증 짝지은 t 검정 | 다소 높음 |
| McNemar 검정 | 낮음 |
| 5x2cv 짝지은 t 검정 | 수용 가능 |

초록의 권고는 학습을 한 번만 할 수 있으면 McNemar 검정, 열 번 할 수 있으면 5x2cv 검정이다. 초록의 검정력 비교는 옮기지 않았다.

Dietterich 3.3~3.4절은 t 검정의 독립 가정이 깨지는 이유로 겹침을 든다. 무작위 분할을 반복하면 검사셋과 학습 데이터가 회차끼리 겹친다. 10겹 교차검증은 검사셋은 겹치지 않지만 학습 데이터 두 개가 표본의 80% 를 공유한다.

5x2cv 는 2겹 교차검증을 5번 반복한다(Dietterich 3.5절). $$i$$ 번째 반복의 두 겹에서 오류율 차이(A 오류율 - B 오류율) $$d_i^{(1)}$$, $$d_i^{(2)}$$ 를 구한다(Dietterich 기호 $$p_i^{(1)}$$, $$p_i^{(2)}$$). 두 값의 평균 $$\bar{d}_i$$ 로 분산 추정 $$s_i^2=(d_i^{(1)}-\bar{d}_i)^2+(d_i^{(2)}-\bar{d}_i)^2$$ 를 만든다. 통계량은 자유도 5 인 t 분포로 근사한다.

$$
\tilde{t}=\frac{d_1^{(1)}}{\sqrt{\frac{1}{5}\sum_{i=1}^{5}s_i^2}}
$$

같은 절은 이 유도에 쓴 가정을 정리한다. 이항분포의 정규근사, 한 반복 안 두 차이의 독립, 반복 간 분산 추정의 독립, 분자와 분모의 독립이다. 논문은 독립 가정 일부가 실제로는 성립하지 않는다고 적는다. 논문 결론부는 다섯 검정을 모두 근사적 검정으로 보아야 하고, 실험이 학습 알고리즘 2개와 데이터셋 3개에 기초하므로 결론이 잠정적이라고 적는다.

출력은 1절의 학습 데이터 3,000건에 GB 와 RF 로 5x2cv 를 적용하고 분할 seed 만 다섯 가지로 바꾼 결과이고, p1(1) 은 $$d_1^{(1)}$$ 이다.

```text
[6] 5x2cv paired t on S (3000 examples), A=GB, B=RF, df=5
  seed=0 p1(1)=+0.0300 t=+4.041 p=0.0099
  seed=1 p1(1)=+0.0113 t=+1.225 p=0.2750
  seed=2 p1(1)=+0.0160 t=+1.353 p=0.2341
  seed=3 p1(1)=+0.0493 t=+5.475 p=0.0028
  seed=4 p1(1)=+0.0240 t=+1.791 p=0.1332
```

같은 데이터와 같은 두 학습 알고리즘에서 p값이 0.0028~0.2750 이다. 이 결과는 이 데이터 하나와 seed 5개에 한정된다.

## 5. 다중 비교 보정: Bonferroni 와 Holm

Demsar(2006) 3.2절은 학습 알고리즘 7개를 짝지은 t 검정 21번으로 비교하는 관행을 예로 들고, 검정을 여러 번 하면 참인 귀무가설 일부가 우연히 기각된다는 점을 문제로 든다. 같은 절은 통제 대상으로 집단별 오류율(family-wise error rate, FWER)을 든다. FWER 은 여러 비교 중 제1종 오류를 하나라도 범할 확률이다.

Bonferroni 보정은 각 p값을 $$\alpha/m$$ 과 비교한다. Holm 절차는 p값을 작은 순서로 정렬해 $$j$$ 번째 p값을 $$\alpha/(m-j+1)$$ 과 비교하고, 처음 기각하지 못한 자리에서 멈춘다. 이 식은 Demsar 3.2.2절의 서술을 이 글의 기호로 옮긴 것이다(원문의 가설 수는 $$k-1$$). Demsar 는 Holm 절차가 Bonferroni-Dunn 검정보다 검정력이 높고 추가 가정이 없다고 적는다.

예제는 분류기 6종의 모든 쌍 15개를 검사 풀 앞 500건에서 McNemar 정확 검정으로 비교하고 statsmodels `multipletests` 로 보정한다. 표는 원래 p값이 큰 5쌍이고, 나머지 10쌍은 세 기준 모두에서 기각됐다.

| 쌍 | 원래 p값 | Bonferroni 조정 | Holm 조정 |
|---|---|---|---|
| LR-DT | 0.00498 | 0.0747 | 0.0249 |
| GB-RF | 0.00643 | 0.0964 | 0.0257 |
| LR-KNN | 0.00815 | 0.122 | 0.0257 |
| LR-NB | 0.0175 | 0.263 | 0.0351 |
| KNN-DT | 0.788 | 1 | 0.788 |

기각 수는 보정 없이 14쌍, Bonferroni 10쌍, Holm 14쌍이다. Bonferroni 기준은 $$0.05/15\approx0.0033$$ 이라 p값 0.00498~0.0175 인 4쌍이 기각에서 빠진다. Holm 기준은 순서가 뒤로 갈수록 느슨해져 11번째 p값은 $$0.05/5=0.01$$, 14번째 p값은 $$0.05/2=0.025$$ 와 비교한다.

귀무가설이 모두 참인 경우는 모의실험으로 본다. 독립 검정 15개를 한 검정군(family)으로 2,000개 검정군을 만든다. 검정마다 불일치 수는 이항분포 Bin(500, 0.2)에서, A 만 틀린 수는 Bin(불일치 수, 0.5)에서 뽑는다.

```text
  P(at least one rejection): raw=0.453 bonferroni=0.035 holm=0.035
  per-test rejection rate=0.0395 (1186/30000)  1-(1-rate)^15=0.454
  1-(1-0.05)^15=0.537
```

기각이 하나 이상 나온 검정군은 보정 없이 45.3%, Bonferroni 와 Holm 은 3.5% 다. 독립 검정 15개에서 각 검정의 기각 확률이 정확히 0.05 이면 $$1-0.95^{15}=0.537$$ 이다. 모의실험에서 검정 하나의 기각률은 0.0395 로(30,000번 중 1,186번) 0.05 보다 낮고, 이 값을 넣은 $$1-(1-0.0395)^{15}$$ 는 0.454 이다. 하나라도 기각되는지는 Bonferroni 와 Holm 모두 가장 작은 p값과 $$\alpha/m$$ 의 비교로 정해지므로 두 값은 항상 같다(이 글의 정리). 실제 15쌍은 같은 검사셋과 같은 분류기를 공유해 독립이 아니며, 이 모의실험은 그 경우를 재지 않는다.

## 6. 여러 데이터셋: Friedman 검정과 사후검정

Demsar 초록은 Demsar 의 용어로 분류기 2개(이 글의 학습 알고리즘)에는 Wilcoxon 부호순위 검정을, 3개 이상에는 Friedman 검정과 사후검정을 권한다. Friedman 검정은 데이터셋마다 학습 알고리즘에 순위를 매기고(동점은 평균 순위) $$l$$ 번째 학습 알고리즘의 평균 순위 $$R_l$$ 을 비교한다(Demsar 3.2.2절).

$$
\chi_F^2=\frac{12N}{k(k+1)}\left[\sum_{l}R_l^2-\frac{k(k+1)^2}{4}\right],\qquad
F_F=\frac{(N-1)\chi_F^2}{N(k-1)-\chi_F^2}
$$

Demsar 는 $$\chi_F^2$$ 의 카이제곱 근사(자유도 $$k-1$$)에 $$N>10$$, $$k>5$$ 를 경험칙으로 든다. $$F_F$$ 는 Iman & Davenport(1980)의 통계량이고 자유도 $$k-1$$, $$(k-1)(N-1)$$ 인 F 분포를 따른다. Friedman 검정에서 귀무가설이 기각되면 사후검정으로 넘어간다. Nemenyi 검정은 모든 쌍을 비교하고, 평균 순위 차이가 임계 차이(critical difference, CD) 이상이면 다르다고 본다.

$$
\text{CD}=q_\alpha\sqrt{\frac{k(k+1)}{6N}}
$$

$$q_\alpha$$ 는 Demsar 표 5(a)의 Nemenyi 검정 임계값이다. Demsar 의 예(표 6, C4.5 변형 4개와 데이터셋 14개)에서 $$\chi_F^2=9.28$$, $$F_F=3.69$$ 이고, 자유도 (3, 39) 인 F 분포의 5% 임계값 2.85 를 넘어 귀무가설을 기각한다.

이 글의 예제는 합성 데이터셋 14개(생성 모수를 무작위로 바꿈, 학습 1,000건과 검사 2,000건)와 학습 알고리즘 6종이다.

```text
  avg rank  LR=4.000 NB=5.357 KNN=3.143 DT=4.786 GB=2.286 RF=1.429
  chi2_F=44.980 (scipy 44.980, p=1.46e-08)  F_F=23.370 p=2.35e-13 df=(5,65)
  Nemenyi CD(alpha=0.05)=2.015
```

CD 2.015 는 표 5(a)에서 $$k=6$$ 일 때의 $$q_{0.05}=2.850$$ 으로 계산했다. 평균 순위 차이가 CD 이상인 쌍은 15쌍 중 6쌍이다. GB 와 RF 의 차이 0.857 은 CD 보다 작다. 2절에서는 데이터셋 하나의 검사셋 2,000건에서 GB 분류기와 RF 분류기의 차이가 기각됐고, 여기서는 데이터셋 14개의 평균 순위로 두 학습 알고리즘이 구분되지 않는다. McNemar 검정은 데이터셋 하나에서 만든 분류기 두 개를, Friedman 검정과 Nemenyi 검정은 여러 데이터셋에 걸친 학습 알고리즘의 순위를 본다(이 글의 정리).

SciPy `friedmanchisquare` 문서는 p값이 표본당 관측 수가 10 을 넘고 반복 표본이 6개를 넘을 때만 신뢰할 수 있다고 적는다. 학습 알고리즘 6종은 Demsar 의 경험칙($$k>5$$)은 만족하고 SciPy 문서의 조건은 만족하지 못한다. 합성 데이터셋 14개는 같은 생성기에서 나왔으므로 이 순위는 실제 과제에 대한 결론이 아니다.

## 7. 통계적 배경: 유의성과 효과 크기

ASA 2016년 성명 보도자료의 다섯째 원칙은 "A p-value, or statistical significance, does not measure the size of an effect or the importance of a result." 이다.

이 글은 정확도 차이와 그 신뢰구간을 효과 크기로 본다. 표는 2절의 GB-RF 쌍과 5절에서 기각되지 않은 KNN-DT 쌍을 검사셋 크기만 바꿔 검정한 결과다. 검사셋은 검사 풀의 앞 n건이라 큰 검사셋이 작은 검사셋을 포함한다. 구간은 짝지은 percentile 부트스트랩이다.

| 쌍(A-B) | 검사셋 크기 | 정확도 차이(B-A) | 95% 신뢰구간 | 정확 검정 p값 |
|---|---|---|---|---|
| GB-RF | 500 | +0.0360 | [+0.0120, +0.0620] | 0.00643 |
| GB-RF | 2,000 | +0.0195 | [+0.0085, +0.0310] | 0.000999 |
| GB-RF | 20,000 | +0.0176 | [+0.0141, +0.0213] | 8.97e-22 |
| KNN-DT | 500 | +0.0080 | [-0.0360, +0.0520] | 0.788 |
| KNN-DT | 2,000 | +0.0110 | [-0.0095, +0.0320] | 0.318 |
| KNN-DT | 20,000 | +0.0022 | [-0.0041, +0.0087] | 0.514 |

이 결과는 합성 데이터 1종의 두 쌍에 한정된다. GB-RF 쌍은 검사셋이 2,000건에서 20,000건으로 늘 때 차이는 0.0195 에서 0.0176 이 됐고 p값은 0.000999 에서 8.97e-22 로 줄었다. 차이가 비슷한데 p값이 작아진 것은 불일치 표본이 135건에서 1,363건으로 늘었기 때문이다(이 글의 정리).

KNN-DT 쌍은 세 크기 모두에서 기각되지 않는다. 20,000건의 구간 [-0.0041, +0.0087] 은 95% 신뢰수준에서 차이가 이 범위 안에 있다는 정보를 준다. 500건의 구간은 폭이 0.088 이라 그 정도로 좁힐 수 없다. 기각 실패만으로는 두 분류기가 같다고 할 수 없고, 차이가 작다고 말하려면 미리 정한 허용 폭과 구간을 비교해야 한다(이 글의 정리).

## 8. 예제 코드

실행 환경은 Python 3.14, NumPy 2.3.5, SciPy 1.17.1, scikit-learn 1.8.0, statsmodels 0.15.0 이다. 본문의 출력 블록은 전체 출력에서 해당 줄을 발췌한 것이다.

```python
"""st-04 예제: 같은 검사셋에서 분류기 비교 (McNemar, 짝지은 부트스트랩, 5x2cv, 다중 비교, Friedman).

실행: python -X utf8 example.py > output.txt
환경: Python 3.14, NumPy 2.3.5, SciPy 1.17.1, scikit-learn 1.8.0, statsmodels 0.15.0
"""
import itertools
import numpy as np
from scipy import stats
from sklearn.base import clone
from sklearn.datasets import make_classification
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from statsmodels.stats.contingency_tables import mcnemar
from statsmodels.stats.multitest import multipletests


def classifiers():
    return {
        "LR": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
        "NB": GaussianNB(),
        "KNN": make_pipeline(StandardScaler(), KNeighborsClassifier(15)),
        "DT": DecisionTreeClassifier(max_depth=5, random_state=0),
        "GB": GradientBoostingClassifier(random_state=0),
        "RF": RandomForestClassifier(200, random_state=0),
    }


def table(ca, cb):
    """Dietterich(1998) 표기. n01: A만 틀림, n10: B만 틀림."""
    n00 = int(np.sum(~ca & ~cb)); n01 = int(np.sum(~ca & cb))
    n10 = int(np.sum(ca & ~cb)); n11 = int(np.sum(ca & cb))
    return n00, n01, n10, n11


def mcnemar_all(ca, cb):
    n00, n01, n10, n11 = table(ca, cb)
    t = [[n00, n01], [n10, n11]]
    return (n00, n01, n10, n11,
            mcnemar(t, exact=True).pvalue,
            mcnemar(t, exact=False, correction=True),
            mcnemar(t, exact=False, correction=False))


def diff_stat(a, b, axis=-1):
    return b.mean(axis=axis) - a.mean(axis=axis)


# ---------- 1. 데이터와 분류기 ----------
X, y = make_classification(n_samples=23000, n_features=20, n_informative=6, n_redundant=2,
                           n_clusters_per_class=2, class_sep=0.8, flip_y=0.03, random_state=42)
Xtr, ytr, Xpool, ypool = X[:3000], y[:3000], X[3000:], y[3000:]
correct = {}
for name, m in classifiers().items():
    correct[name] = m.fit(Xtr, ytr).predict(Xpool) == ypool
N_MAIN = 2000
print("[1] accuracy on test set (first 2000 of pool) / full pool 20000")
for name, c in correct.items():
    print(f"  {name:3s} acc2000={c[:N_MAIN].mean():.4f} acc20000={c.mean():.4f}")

# ---------- 2. McNemar: A=GB, B=RF ----------
ca, cb = correct["GB"][:N_MAIN], correct["RF"][:N_MAIN]
n00, n01, n10, n11, p_exact, r_cc, r_nc = mcnemar_all(ca, cb)
print("\n[2] McNemar, A=GB, B=RF, n=2000")
print(f"  n00={n00} n01={n01} n10={n10} n11={n11}  discordant={n01 + n10}")
print(f"  acc_A={ca.mean():.4f} acc_B={cb.mean():.4f} diff(B-A)={(n01 - n10) / N_MAIN:.4f}")
print(f"  exact binomial     p={p_exact:.4f}  (scipy binomtest p={stats.binomtest(min(n01, n10), n01 + n10, 0.5).pvalue:.4f})")
print(f"  chi2 corrected     stat={r_cc.statistic:.4f} p={r_cc.pvalue:.4f}  (manual stat={(abs(n01 - n10) - 1) ** 2 / (n01 + n10):.4f})")
print(f"  chi2 uncorrected   stat={r_nc.statistic:.4f} p={r_nc.pvalue:.4f}")

# ---------- 3. 표준오차: 독립 가정 vs 짝지은 구조 ----------
pa, pb = 1 - ca.mean(), 1 - cb.mean()
se_indep = np.sqrt(pa * (1 - pa) / N_MAIN + pb * (1 - pb) / N_MAIN)
d = cb.astype(float) - ca.astype(float)
se_pair = d.std(ddof=1) / np.sqrt(N_MAIN)
print("\n[3] standard error of diff(B-A)")
print(f"  independent-samples formula se={se_indep:.5f}")
print(f"  paired (per-example difference) se={se_pair:.5f}  ratio={se_indep / se_pair:.2f}")
print(f"  agreement rate={(n00 + n11) / N_MAIN:.4f}")

# ---------- 4. 짝지은 부트스트랩 ----------
print("\n[4] bootstrap 95% CI of diff(B-A), n_resamples=9999")
for paired in (True, False):
    for method in ("percentile", "BCa"):
        res = stats.bootstrap((ca.astype(float), cb.astype(float)), diff_stat, paired=paired,
                              vectorized=True, n_resamples=9999, confidence_level=0.95,
                              method=method, rng=np.random.default_rng(0))
        ci = res.confidence_interval
        print(f"  paired={str(paired):5s} {method:10s} [{ci.low:.4f}, {ci.high:.4f}] "
              f"width={ci.high - ci.low:.4f} boot_se={res.standard_error:.5f}")

# ---------- 5. 검사셋 크기와 p값 ----------
print("\n[5] test-set size vs p-value (first n of pool)")
for a, b in (("GB", "RF"), ("KNN", "DT")):
    for n in (500, 2000, 20000):
        xa, xb = correct[a][:n], correct[b][:n]
        _, m01, m10, _, pe, _, _ = mcnemar_all(xa, xb)
        res = stats.bootstrap((xa.astype(float), xb.astype(float)), diff_stat, paired=True,
                              vectorized=True, n_resamples=9999, method="percentile",
                              rng=np.random.default_rng(0))
        ci = res.confidence_interval
        print(f"  A={a:3s} B={b:3s} n={n:5d} n01={m01:4d} n10={m10:4d} diff={(m01 - m10) / n:+.4f} "
              f"CI=[{ci.low:+.4f}, {ci.high:+.4f}] exact_p={pe:.3g}")

# ---------- 6. 5x2cv paired t (Dietterich 1998), A=GB, B=RF, S=학습 3000건 ----------
print("\n[6] 5x2cv paired t on S (3000 examples), A=GB, B=RF, df=5")
base = classifiers()
for seed in range(5):
    s2, p11 = [], None
    for rep in range(5):
        skf = StratifiedKFold(2, shuffle=True, random_state=seed * 100 + rep)
        ps = []
        for tr, te in skf.split(Xtr, ytr):
            ea = 1 - clone(base["GB"]).fit(Xtr[tr], ytr[tr]).score(Xtr[te], ytr[te])
            eb = 1 - clone(base["RF"]).fit(Xtr[tr], ytr[tr]).score(Xtr[te], ytr[te])
            ps.append(ea - eb)
        if p11 is None:
            p11 = ps[0]
        pbar = (ps[0] + ps[1]) / 2
        s2.append((ps[0] - pbar) ** 2 + (ps[1] - pbar) ** 2)
    t = p11 / np.sqrt(np.mean(s2))
    print(f"  seed={seed} p1(1)={p11:+.4f} t={t:+.3f} p={2 * stats.t.sf(abs(t), 5):.4f}")

# ---------- 7. 다중 비교: 6개 분류기의 15쌍, n=500 ----------
print("\n[7] all 15 pairs, exact McNemar, n=500, alpha=0.05")
names = list(correct)
pairs = list(itertools.combinations(names, 2))
pvals = np.array([mcnemar_all(correct[a][:500], correct[b][:500])[4] for a, b in pairs])
rej_b, adj_b, _, _ = multipletests(pvals, alpha=0.05, method="bonferroni")
rej_h, adj_h, _, _ = multipletests(pvals, alpha=0.05, method="holm")
for i in np.argsort(pvals):
    a, b = pairs[i]
    print(f"  {a:3s}-{b:3s} raw={pvals[i]:.3g} bonf={adj_b[i]:.3g} holm={adj_h[i]:.3g} "
          f"reject raw/bonf/holm={int(pvals[i] < 0.05)}/{int(rej_b[i])}/{int(rej_h[i])}")
print(f"  rejected: raw={int(np.sum(pvals < 0.05))} bonferroni={int(rej_b.sum())} holm={int(rej_h.sum())}")

# ---------- 8. 귀무가설이 참일 때 15번 검정 ----------
print("\n[8] null simulation: 15 independent exact tests per family, 2000 families")
rng = np.random.default_rng(1)
any_raw = any_bonf = any_holm = 0
n_reject = n_tests = 0
for _ in range(2000):
    nd = rng.binomial(500, 0.2, size=15)            # 불일치 쌍 수
    k = rng.binomial(nd, 0.5)                        # 귀무가설: n01 ~ Bin(nd, 0.5)
    pv = np.array([stats.binomtest(int(ki), int(ni), 0.5).pvalue for ki, ni in zip(k, nd)])
    any_raw += np.any(pv < 0.05)
    n_reject += int(np.sum(pv < 0.05)); n_tests += pv.size
    any_bonf += multipletests(pv, 0.05, "bonferroni")[0].any()
    any_holm += multipletests(pv, 0.05, "holm")[0].any()
print(f"  P(at least one rejection): raw={any_raw / 2000:.3f} bonferroni={any_bonf / 2000:.3f} holm={any_holm / 2000:.3f}")
r = n_reject / n_tests
print(f"  per-test rejection rate={r:.4f} ({n_reject}/{n_tests})  1-(1-rate)^15={1 - (1 - r) ** 15:.3f}")
print(f"  1-(1-0.05)^15={1 - 0.95 ** 15:.3f}")

# ---------- 9. 여러 데이터셋: Friedman + Nemenyi (Demsar 2006) ----------
print("\n[9] Friedman over 14 synthetic data sets, 6 classifiers")
rng = np.random.default_rng(7)
acc = []
for i in range(14):
    Xi, yi = make_classification(n_samples=3000, n_features=20,
                                 n_informative=int(rng.integers(3, 11)), n_redundant=2,
                                 n_clusters_per_class=int(rng.integers(1, 4)),
                                 class_sep=float(rng.uniform(0.5, 1.5)),
                                 flip_y=float(rng.uniform(0.0, 0.1)), random_state=100 + i)
    acc.append([m.fit(Xi[:1000], yi[:1000]).score(Xi[1000:], yi[1000:]) for m in classifiers().values()])
acc = np.array(acc)
ranks = stats.rankdata(-acc, axis=1)
R = ranks.mean(0)
N, k = acc.shape
chi2 = 12 * N / (k * (k + 1)) * (np.sum(R ** 2) - k * (k + 1) ** 2 / 4)
ff = (N - 1) * chi2 / (N * (k - 1) - chi2)
fr = stats.friedmanchisquare(*acc.T)
print("  mean acc  " + " ".join(f"{n}={v:.4f}" for n, v in zip(names, acc.mean(0))))
print("  avg rank  " + " ".join(f"{n}={v:.3f}" for n, v in zip(names, R)))
print(f"  chi2_F={chi2:.3f} (scipy {fr.statistic:.3f}, p={fr.pvalue:.3g})  F_F={ff:.3f} "
      f"p={stats.f.sf(ff, k - 1, (k - 1) * (N - 1)):.3g} df=({k - 1},{(k - 1) * (N - 1)})")
cd = 2.850 * np.sqrt(k * (k + 1) / (6 * N))        # q_0.05, k=6: Demsar(2006) Table 5(a)
print(f"  Nemenyi CD(alpha=0.05)={cd:.3f}")
order = np.argsort(R)
for i, j in itertools.combinations(order, 2):
    if abs(R[i] - R[j]) >= cd:
        print(f"  differ: {names[i]} vs {names[j]} (rank diff {abs(R[i] - R[j]):.3f})")
```

## AI와 사람의 역할

AI 에이전트는 Dietterich(1998) 사전 공개본 PDF 를 쪽 이미지로, Demsar(2006) PDF 와 ASA 보도자료를 글자 추출로 읽었다. SciPy 와 statsmodels 문서 4개는 페이지 본문에서 기본값, 매개변수, 조건 문장을 대조했다. 예제 코드를 seed 고정으로 실행하고 출력을 표로 옮겼다.

사람은 이 글의 정리로 표시한 해석을 확인한다. 2절 정확 검정 식, 5절 두 FWER 값이 같은 이유, 6절 두 검정의 대상 구분, 7절 기각 실패 해석이 그 예다. 실제 과제에서 어느 정도의 정확도 차이를 의미 있게 볼지는 오분류 비용을 아는 사람이 정한다.

## 참고 자료

- Dietterich, T. G. (1998). Approximate Statistical Tests for Comparing Supervised Classification Learning Algorithms. Neural Computation, 10(7), 1895-1923. 이 글은 1997-12-30 자 사전 공개본의 초록, 1절 뒷부분, 2~3절, 결론부를 읽었다. https://sci2s.ugr.es/keel/pdf/algorithm/articulo/dietterich1998.pdf
- Demsar, J. (2006). Statistical Comparisons of Classifiers over Multiple Data Sets. Journal of Machine Learning Research, 7, 1-30. 초록, 3.2절, 표 5, 표 6. https://www.jmlr.org/papers/volume7/demsar06a/demsar06a.pdf
- American Statistical Association (2016-03-07). American Statistical Association Releases Statement on Statistical Significance and P-Values (보도자료). https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf
- statsmodels 문서(0.15.0). statsmodels.stats.contingency_tables.mcnemar. https://www.statsmodels.org/stable/generated/statsmodels.stats.contingency_tables.mcnemar.html
- statsmodels 문서(0.15.0). statsmodels.stats.multitest.multipletests. https://www.statsmodels.org/stable/generated/statsmodels.stats.multitest.multipletests.html
- SciPy 문서(1.18.0). scipy.stats.bootstrap. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html
- SciPy 문서(1.18.0). scipy.stats.friedmanchisquare. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.friedmanchisquare.html
