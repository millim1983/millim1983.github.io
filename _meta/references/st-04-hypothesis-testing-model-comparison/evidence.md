# st-04-hypothesis-testing-model-comparison 근거 메모

작성일 2026-12-15 (자료 열람 2026-12-07, 독립 검토 반영과 예제 재실행 2026-12-15). 초안: `_drafts/deep/st-04-hypothesis-testing-model-comparison.md`

## 직접 열어 본 1차 자료 (7개)

| 약칭 | 자료 | 읽은 범위 | 읽은 방법 |
|---|---|---|---|
| D98 | Dietterich (1998) Approximate Statistical Tests for Comparing Supervised Classification Learning Algorithms. 1997-12-30 자 사전 공개본 24쪽. https://sci2s.ugr.es/keel/pdf/algorithm/articulo/dietterich1998.pdf | 1쪽(초록), 5~12쪽(1절 뒷부분, 2절, 3.1~3.5절), 22쪽(결론부) | PDF 글자 추출이 깨져 쪽 이미지(95dpi)로 판독 |
| Dem06 | Demsar (2006) JMLR 7:1-30. https://www.jmlr.org/papers/volume7/demsar06a/demsar06a.pdf | 초록, 3.2절~3.2.2절, 표 5, 표 6 (2.1절, 3.1.4절도 읽었으나 본문에서 뺌) | PDF 글자 추출 |
| ASA | ASA 보도자료 2016-03-07. https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf | 전문 3쪽 | PDF 글자 추출 |
| SM-mc | statsmodels 0.15.0 문서 mcnemar | 시그니처, 매개변수, 반환, Notes | WebFetch 요약 후 2026-12-15 페이지 HTML 을 내려받아 본문 문장 대조 |
| SM-mt | statsmodels 0.15.0 문서 multipletests | 시그니처, 방법 목록, Notes | 위와 같음 |
| SP-bs | SciPy 1.18.0 문서 scipy.stats.bootstrap | 시그니처, paired, method, 절차, 참고문헌 | 위와 같음 |
| SP-fr | SciPy 1.18.0 문서 scipy.stats.friedmanchisquare | 시그니처, 반환, Notes, 참고문헌 | 위와 같음 |

- 예제 실행 SciPy 는 1.17.1, 문서 페이지 표시는 1.18.0 이다. 본문 참고 자료에 문서 버전을 적었다.
- statsmodels 는 시스템 Python 에 없어 임시 폴더(`.claude/jobs/7f3693de/tmp/st04/pylib`)에 `pip install --target` 으로 0.15.0 을 받아 PYTHONPATH 로 실행했다.

## 본문 주장별 출처

| 절 | 주장 | 출처 |
|---|---|---|
| 1 | 변동 원인 네 가지(검사 데이터, 학습 데이터, 내부 무작위성, 무작위 분류 오류) | D98 5쪽 |
| 1 | 2x2 표 n00, n01, n10, n11 정의 | D98 7쪽 3.1절 |
| 1 | 정확도 차이 = (n01-n10)/n | 이 글의 정리 (표 정의에서 계산) |
| 1 | 두 비율의 차이 검정은 독립 가정, 같은 검사셋이라 독립 아님 | D98 8쪽 3.2절 |
| 1 | 대안 표준오차 sqrt(n01+n10)/n | D98 8쪽 se' 식 |
| 1 | n00=214, n01=87, n10=48, n11=1651, 정확도 0.8495/0.8690, 차이 0.0195 | output.txt [2] |
| 1 | se 0.01099, 0.00579, 비 1.90, 일치율 0.9325 | output.txt [3] |
| 1 | 독립 가정 표준오차 식(합동하지 않은 식) | example.py [3] 의 계산식 |
| 2 | 통계량 식, 자유도 1, 연속성 보정 이유, 임계값 3.841459 | D98 7쪽 |
| 2 | mcnemar 의 exact=True 기본, 이항분포, exact=False 는 카이제곱, correction | SM-mc |
| 2 | 정확 검정 식(작은 쪽 꼬리 확률의 2배, 상한 1) | 이 글의 정리. output.txt [2] 에서 statsmodels 값과 scipy binomtest 값 일치(0.0010)로 확인 |
| 2 | p 0.0010, 0.0011, 0.0008, 통계량 10.6963, 11.2667 | output.txt [2] |
| 2 | 한계 두 가지 | D98 7~8쪽 |
| 3 | bootstrap 절차 3단계, paired, 기본값 9999 | SP-bs |
| 3 | 표 2행 구간, 폭, 부트스트랩 표준오차(0.00577, 0.01085), percentile 과 BCa 동일 | output.txt [4] |
| 3 | paired=False 는 두 정오 배열의 상관을 끊음 | 이 글의 정리 (SP-bs 의 「independently resamples the elements of each array」에서) |
| 3 | 구간이 검사 표본 추출 변동만 반영 | 이 글의 정리 (분류기를 고정하고 검사 표본만 재추출) |
| 4 | 표 5행 제1종 오류 평가, 권고(한 번만 실행 가능하면 McNemar, 열 번 가능하면 5x2cv) | D98 초록 (쪽 이미지 재확인) |
| 4 | 무작위 분할 반복은 검사셋과 학습 데이터가 겹침, 10겹은 학습 데이터 80% 공유 | D98 9쪽 3.3~3.4절 |
| 4 | 5x2cv 절차, s_i^2, 통계량, 자유도 5 | D98 10쪽 |
| 4 | 가정 네 가지, 독립 가정이 거짓이라는 서술 | D98 11~12쪽 |
| 4 | 근사적 검정, 학습 알고리즘 2개와 데이터셋 3개, 잠정적 결론 | D98 22쪽 |
| 4 | seed 5개 결과 | output.txt [6] |
| 5 | 7개 알고리즘 21번 t 검정 예, FWER 정의 | Dem06 3.2절 |
| 5 | Holm 절차(작은 p부터 alpha/(k-i) 와 비교, 실패하면 멈춤), Holm 이 Bonferroni-Dunn 보다 검정력 높고 추가 가정 없음 | Dem06 3.2.2절 12~13쪽. 기호는 m, j 로 바꿈 |
| 5 | Bonferroni: alpha 를 비교 수로 나눔 | Dem06 3.2.2절 (Bonferroni-Dunn 설명) |
| 5 | 표 5행, 기각 수 14/10/14 | output.txt [7] |
| 5 | 0.05/2 = 0.025 | 손계산 |
| 5 | 0.05/15 = 0.0033, 0.05/5 = 0.01 | 손계산 |
| 5 | 모의실험 0.453, 0.035, 0.035, 이론값 0.537, 검정 하나의 기각률 0.0395(1186/30000), 0.454 | output.txt [8] |
| 5 | Bonferroni 와 Holm 의 FWER 이 같은 이유 | 이 글의 정리 (두 절차 모두 최소 p값을 alpha/m 과 비교) |
| 6 | 초록의 권고(Wilcoxon, Friedman + 사후검정) | Dem06 초록 |
| 6 | Friedman 식, F_F 식, 경험칙 N>10 k>5, Iman & Davenport | Dem06 3.2.2절 11쪽 |
| 6 | CD 식, q 임계값 표 5(a), k=6 의 q0.05 = 2.850 | Dem06 11~12쪽 |
| 6 | 표 6 예: 9.28, 3.69, F(3,39) 임계값 2.85 | Dem06 13~14쪽 |
| 6 | 귀무가설 기각 뒤 사후검정 | Dem06 11쪽 |
| 6 | 평균 순위, chi2_F 44.980, F_F 23.370, CD 2.015, 다른 쌍 6개, RF-GB 차이 0.857 | output.txt [9], 0.857 은 2.286-1.429 손계산 |
| 6 | SciPy 문서의 p값 신뢰 조건(n > 10, 반복 표본 6개 초과) | SP-fr Notes |
| 7 | ASA 다섯째 원칙 원문 | ASA 2쪽 |
| 7 | 표 6행 | output.txt [5] |
| 7 | 폭 0.088, 불일치 1,363건 | 손계산 (0.0520+0.0360, 858+505) |
| 8 | 실행 환경 버전 | 실행 시 출력한 버전 문자열 |

## 확인 못 해 뺀 주장

- McNemar(1947) 원 논문 내용: 원문을 열지 못했다. McNemar 검정 서술은 D98 3.1절(Everitt 1977 인용)과 statsmodels 문서에만 기댔다.
- Efron & Tibshirani(1993) An Introduction to the Bootstrap 본문: 공개본을 찾지 못했다. 본문에서 인용하지 않았다. percentile 과 BCa 의 이론적 차이 설명은 뺐다.
- Alpaydin(1999) 5x2cv F 검정의 식: 원문 미확인이라 다루지 않았다.
- D98 본문의 제1종 오류 수치, 검정력 수치(4~5절 실험 표와 그림): 해당 쪽을 읽지 않아 초록 수준 평가만 표로 옮겼다. 초록의 검정력 비교는 본문에 옮기지 않았다고 밝혔다. 10겹 t 검정의 오류가 목표의 두 배까지라는 결론부 문장도 뺐다.
- Wilcoxon 부호순위 검정의 절차: Dem06 3.1.3절에 있으나 분량 때문에 권고 사실만 적었다.
- Hochberg, Hommel 절차와 FDR: Dem06 에 서술이 있으나 범위 밖으로 뺐다.
- 5절 검정 하나의 기각률이 0.05 보다 낮은 원인(정확 검정의 이산성)은 따로 검증하지 않아 본문에 원인을 적지 않고 기각률 값만 실었다.
- Bouckaert & Frank(2004), Nadeau & Bengio(2000): Dem06 2.1절의 2차 서술뿐이라 분량 조정 때 뺐다.
- Dem06 표 6 예의 Holm 2개, Bonferroni-Dunn 1개 기각과 Hochberg 비교: 분량 때문에 뺐다.
- ASA 셋째 원칙, Dem06 3.1.4절의 검정 해석 문장: 분량 때문에 뺐다.
- SciPy bootstrap 기본 method 가 BCa 라는 점, 참고문헌이 Efron & Tibshirani 라는 점: 문서에서 확인했으나 분량 때문에 뺐다.
- 효과 크기 지표(Cohen 의 h, 오즈비 등)와 그 기준값: 출처를 열지 않아 다루지 않았다. 효과 크기는 정확도 차이와 그 신뢰구간으로만 다뤘다.
- 출처 없는 일반화(「실무에서 McNemar 를 가장 많이 쓴다」 류): 쓰지 않았다.

## 예제 범위

- 합성 데이터 1종(make_classification, random_state=42), 학습 3,000건 한 벌, 분류기 6종 고정 seed. 결론은 이 조건에 한정된다.
- [5] 는 같은 검사 풀의 앞 n건이라 세 크기의 표본이 서로 포함 관계다.
- [8] 모의실험은 독립 검정을 가정했다. 실제 15쌍은 독립이 아니다.
- [9] 합성 데이터셋 14개는 같은 생성기에서 모수만 바꾼 것이다.
