# evidence: st-01-probability-distributions-model-outputs

열람일: 2026-12-01. PDF 는 내려받아 PyMuPDF 로 텍스트 추출 후 해당 절을 직접 읽음.

## 출처 목록

| # | 출처 | 확인 방법 | 읽은 위치 · 쓴 내용 |
|---|---|---|---|
| S1 | Guo, Pleiss, Sun, Weinberger (2017) On Calibration of Modern Neural Networks, ICML, arXiv:1706.04599 v2 | PDF 전문 텍스트 추출 | 1절 그림 1 (CIFAR-100, LeNet 오류 44.9, ResNet-110 오류 30.6, ResNet 과신), 1절 응용 사례(자율주행 · 의료 · 언어모델 결합), 2절 식 (1) 완전 보정 정의 · 100건 중 80건 예, 신뢰도 다이어그램 한계(구간 표본 수 미표시), 식 (3) ECE (Naeini 2015), 3절 그림 2 (깊이 · 폭 · BN · weight decay 감소 시 ECE 악화), 4.2절 온도 스케일링 식 (9) · T 는 검증셋 NLL 최소화 · 정확도 불변 · T→∞ 1/K, T→0 점질량, 표 1 ECE M=15 CIFAR-100 ResNet 110 16.53% → 1.26% |
| S2 | Hinton, Vinyals, Dean (2015) Distilling the Knowledge in a Neural Network, arXiv:1503.02531 | PDF 전문 텍스트 추출 | 2절: 높은 온도의 softmax 로 soft target 생성, 학생도 같은 온도로 학습 |
| S3 | scikit-learn 1.16 Probability calibration (문서 1.9.1 판) | 웹 문서 직접 열람 | calibration_curve · CalibrationDisplay, CalibratedClassifierCV method sigmoid(Platt) · isotonic · temperature, sigmoid · temperature 는 순위 보존, isotonic 은 동점으로 AUC 변화 · 소표본 과적합 |
| S4 | Bishop (2006) PRML | 절 번호는 기존 지식(목차) 기준, 본문 미재열람 | 1.2.5 가우스 잡음과 곡선 적합, 1.5 결정 이론, 2.1 베르누이, 2.2 다항(범주형), 3.1.1 최대우도와 최소제곱, 4.3.2 로지스틱 회귀, 4.3.4 다중 클래스 로지스틱 회귀, 5.6 혼합 밀도 네트워크. 발행 전 절 번호 재확인 권장 |
| S5 | Naeini, Cooper, Hauskrecht (2015) AAAI | Guo et al. 의 인용으로 확인, 본문 미열람 | ECE 제안 |
| S6 | Platt (1999) | scikit-learn 문서의 sigmoid 방법 설명으로 확인, 본문 미열람 | Platt 스케일링 |

## 실행 결과 (seed 고정)

- 환경: Python 3.14.0, SciPy 1.17.1, NumPy 2.3.5
- example.py (본문 7절 코드와 동일): 온도 표 (T=0.5/1/2/5), sigmoid(2)=softmax([2,0])[0]=0.8808, fitted T 2.451, ECE 0.2833 → 0.0075, acc 0.4404 동일, 평균 신뢰도 0.7237 → 0.4441, NLL 2.1705 → 1.6097
- 시뮬레이션 설계: 10클래스, 참 로짓 N(0, 1.5²), 레이블은 softmax(참 로짓) 표본추출, 모델 로짓 = 2.5 x 참 로짓, 검증 10,000 / 평가 10,000

## 수식 렌더

- 테마 jekyll-theme-chirpy 7.5. front matter `math: true` 추가. 줄 안 수식은 `$$...$$`, 목록 안 수식 없음
- 표 머리 칸 안의 `$$y$$`, `$$\mu$$` 는 `|` 를 포함하지 않아 표 구문과 충돌 없음
