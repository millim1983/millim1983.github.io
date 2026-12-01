# evidence: st-03-classification-metrics-statistics

열람일: 2026-12-01. PDF 는 내려받아 PyMuPDF 로 텍스트 추출 후 해당 절을 직접 읽음.

## 출처 목록

| # | 출처 | 확인 방법 | 읽은 위치 · 쓴 내용 |
|---|---|---|---|
| S1 | Fawcett (2006) An introduction to ROC analysis, Pattern Recognition Letters 27(8) 861-874 | PDF 전문 (www2.cs.uh.edu 사본) 텍스트 추출 | 4.2 Class skew: ROC 는 클래스 분포 변화에 불변, accuracy · precision 은 두 열을 써서 민감. 7절: AUC = 무작위 양성이 무작위 음성보다 높게 순위 매겨질 확률, Wilcoxon 순위 검정과 동치 |
| S2 | Saito & Rehmsmeier (2015) PLoS ONE 10(3) e0118432 | 논문 페이지 초록 | 불균형 데이터에서 ROC 는 오해 소지, PR 플롯이 더 정보적 |
| S3 | Davis & Goadrich (2006) ICML | 서지 정보만 (본문 미열람) | ROC 지배 시 PR 지배 정리. 서지사항(쪽수 233-240)은 기존 지식, 본문 재확인 권장 |
| S4 | Wilson (1927) JASA 22(158) 209-212 | Wikipedia Binomial proportion confidence interval 의 인용 정보 + 공식 | Wilson 구간 공식 |
| S5 | Brown, Cai & DasGupta (2001) Statistical Science 16(2) 101-133 | 초록 · 색인 발췌 (Project Euclid, 검색 결과) | Wald 포함확률 불규칙, 작은 n 은 Wilson · Jeffreys, 큰 n 은 Agresti-Coull 권고 |
| S6 | Efron (1979) Annals of Statistics 7(1) 1-26 | 서지 정보만 | 부트스트랩 원논문 |
| S7 | Efron & Tibshirani (1993) An Introduction to the Bootstrap | 서지 정보만 | BCa 구간 |
| S8 | scikit-learn `average_precision_score` 문서 | 웹 문서 직접 열람 | AP 식, 비보간, 사다리꼴 보간은 낙관적일 수 있음 |
| S9 | SciPy `binomtest.proportion_ci(method="wilson")`, `scipy.stats.bootstrap` | 로컬 실행으로 동작 확인 (bootstrap 기본값 BCa 는 문서 기준 기존 지식) | Wilson 구간 계산 |

## 실행 결과 (seed 고정)

- 환경: Python 3.14.0, scikit-learn 1.8.0, SciPy 1.17.1, NumPy 2.3.5
- example.py (본문 5절 코드와 동일): TN FP FN TP = 9888 12 80 20, 기준선 0.99, accuracy 0.9908, ROC-AUC 0.970, AP 0.403, recall 0.2 [0.133, 0.289], precision 0.625 [0.453, 0.771], boot ROC-AUC [0.954, 0.982], boot AP [0.308, 0.510]
- wilson_table.py: 정확도 0.95 에서 n=100/400/1000/4000/10000 Wilson 구간 (본문 8절 표). 수식 구현과 SciPy 결과 일치 확인

## 가정값 (본문에 가정으로 명시)

- 3절: 양성 100, 음성 9,900, TPR 0.8, FPR 0.02 → FP 198, 정밀도 0.29
- 8절: 예상 정확도 95%, 오차 한계 ±1%p → n ≈ 1,825
- 9절: 검사셋 1,000건(양성 300, 음성 700) 문장 예시

## 수식 렌더

- 테마 jekyll-theme-chirpy 7.5. Chirpy 공식 글 「Writing a New Post」: math 는 front matter `math: true` 필요, 블록은 앞뒤 빈 줄 + `$$`, 줄 안 수식도 `$$...$$`, 목록 안은 `\$$`
- 본문은 `math: true` 추가, 목록 · 표 안에는 수식을 넣지 않음
