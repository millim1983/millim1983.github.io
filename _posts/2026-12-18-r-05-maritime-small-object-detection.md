---
layout: post
title: "해상 소형 객체 탐지 (익수자 탐지, 해양 드론 데이터셋, AP 평가 지표)"
subtitle: "COCO 소형 객체 기준과 AP 계산, SeaDronesSee · MOBDrone · AFO 비교, SAHI · FPN · 증강 논문 수치"
categories: [ax]
tags: [small-object-detection, maritime-search-and-rescue, seadronessee, mobdrone, afo-dataset, coco-evaluation, average-precision, iou, sahi, feature-pyramid-network]
toc: true
mermaid: false
math: true
status: published
date: 2026-12-18 14:59:24 +09:00
---

이 글은 드론 이미지에서 물에 빠진 사람(익수자)을 찾는 해상 소형 객체 탐지를 정리한 스터디 노트다. 근거는 글 끝 참고 자료의 논문과 공식 문서다. 탐지 결과를 표류 예측과 관제 화면으로 넘기는 뒤쪽 구성은 [해양 디지털트윈 구성](/ax/dt-01-ocean-digital-twin-architecture/) 글에서 다뤘다.

## 1. 소형 객체의 정의

COCO 평가 문서는 객체를 면적으로 세 구간으로 나눈다. 면적이 32² 픽셀보다 작으면 small, 32² 과 96² 사이면 medium, 96² 보다 크면 large 다.

Cheng 외(2023)의 서베이는 소형 객체 기준이 데이터셋마다 다르다고 정리한다. 이 서베이가 만든 SODA 벤치마크는 면적 1,024 픽셀 이하를 Small 로 두고 다시 셋으로 나눈다.

| 구간 (Cheng 외 2023, SODA) | 면적 (픽셀) | 정사각형으로 환산한 한 변 |
|---|---|---|
| extremely Small | 0 초과 144 이하 | 12 픽셀 이하 |
| relatively Small | 144 초과 400 이하 | 12 초과 20 이하 |
| generally Small | 400 초과 1,024 이하 | 20 초과 32 이하 |

한 변 환산은 면적의 제곱근을 이 글에서 계산한 값이다.

Kisantal 외(2019)는 COCO 에서 소형 객체의 비중을 세 가지로 셌다. 객체 수로는 41.43% 다. 소형 객체가 하나라도 있는 이미지는 51.82% 다. 주석된 객체 면적 합계에서는 1.23% 다.

## 2. 탐지가 어려운 이유

Cheng 외(2023)는 어려움을 네 가지로 든다.

- 정보 손실: 특징 추출기가 해상도를 줄여 가는 동안 소형 객체의 약한 신호가 사라진다.
- 잡음 섞인 특징: 해상도가 낮아 객체 특징에 배경과 이웃 객체가 섞인다.
- 박스 오차에 대한 낮은 허용도: 같은 픽셀 수만큼 어긋나도 작은 박스의 IoU 가 더 많이 떨어진다.
- 양성 표본 부족: 앵커나 기준점과 겹치는 면적이 작아 학습 때 양성으로 배정되는 표본이 적다.

이 글은 넷째 항목의 예로 Kisantal 외(2019)의 수치를 든다. 이 논문이 Mask R-CNN 의 앵커 배정을 센 결과, 양성으로 배정된 앵커 가운데 소형 객체 몫은 29.96% 였다. 앵커와 정답 박스의 최대 IoU 평균은 소형 0.29, 중형 0.57, 대형 0.66 이었다. 셋째 항목은 3절에서 계산한다.

## 3. AP 계산과 IoU (통계적 배경)

### 3.1 AP 의 정의

탐지기는 박스와 신뢰 점수를 낸다. 예측 박스 A 와 정답 박스 B 의 겹침은 IoU 로 잰다.

$$
\text{IoU}=\frac{|A\cap B|}{|A\cup B|}
$$

IoU 문턱 $$t$$ 이상으로 정답과 일대일로 짝지어진 예측은 참양성(TP), 짝을 얻지 못한 예측은 거짓양성(FP)이다. 점수가 높은 예측부터 짝을 정한다. 예측을 점수 내림차순으로 누적하면 재현율 $$r$$ 과 정밀도 $$p(r)$$ 의 곡선이 나온다. AP 는 이 곡선 아래 면적이다. COCO 공식 구현 pycocotools 는 먼저 정밀도를 재현율에 대해 증가하지 않는 값으로 고친다. 그다음 재현율 0, 0.01, ..., 1 의 101개 지점에서 정밀도를 읽어 평균한다.

$$
\text{AP}_t=\frac{1}{101}\sum_{r\in\{0,\,0.01,\,\dots,\,1\}}\ \max_{r'\ge r}p(r')
$$

COCO 평가 문서의 AP 는 $$t$$ 를 0.50 부터 0.95 까지 0.05 간격 10개로 바꿔 구한 값의 평균이고, 클래스 전체에 대해 다시 평균한다. AP50 과 AP75 는 $$t$$ 를 0.50, 0.75 하나로 고정한 값이다. AP_small 은 1절의 small 구간 객체만으로 계산한 AP 다. 이미지당 예측은 점수 상위 100개까지만 센다.

### 3.2 작은 박스에서 IoU 가 민감한 이유

한 변이 $$s$$ 픽셀인 정사각형 정답 박스가 있고, 같은 크기의 예측 박스가 가로와 세로로 $$d$$ 픽셀씩 어긋났다고 가정하자. 겹친 면적은 $$(s-d)^2$$ 이므로 IoU 는 다음과 같다.

$$
\text{IoU}(s,d)=\frac{(s-d)^2}{2s^2-(s-d)^2}
$$

같은 $$d$$ 에서 $$s$$ 가 작을수록 IoU 가 낮다. Cheng 외(2023)의 Fig. 1 은 대각 방향 6픽셀 이동의 IoU 를 20x20 박스 32.5%, 40x40 박스 56.6%, 70x70 박스 71.8% 로 제시한다. 위 식에 $$d=6$$ 을 넣으면 같은 값이 나온다. 아래 코드는 이 식과 pycocotools 방식의 101점 AP 를 구현한 예제의 일부다. 전체 스크립트는 근거 메모의 example.py 이고, 실행 환경은 Python 3.14.0, NumPy 2.3.5 다.

```python
import numpy as np

IOU_THRS = np.linspace(0.5, 0.95, 10)
REC_THRS = np.linspace(0.0, 1.0, 101)

def iou_shift(s, dx, dy):
    iw = np.clip(s - np.abs(dx), 0, None)
    ih = np.clip(s - np.abs(dy), 0, None)
    inter = iw * ih
    return inter / (2.0 * s * s - inter)

def ap_101(scores, is_tp, n_gt):
    order = np.argsort(-scores, kind="mergesort")
    tp = np.cumsum(is_tp[order]); fp = np.cumsum(~is_tp[order])
    rc = tp / n_gt; pr = tp / (tp + fp)
    for i in range(len(pr) - 1, 0, -1):
        if pr[i] > pr[i - 1]:
            pr[i - 1] = pr[i]
    inds = np.searchsorted(rc, REC_THRS, side="left")
    q = np.zeros(len(REC_THRS)); ok = inds < len(pr)
    q[ok] = pr[inds[ok]]
    return q.mean()

def simulate(s, sigma, rng, n_gt=2000, n_fp=400):
    dx = rng.normal(0.0, sigma, n_gt); dy = rng.normal(0.0, sigma, n_gt)
    iou = iou_shift(s, dx, dy)
    scores = np.concatenate([rng.uniform(0.3, 1.0, n_gt),
                             rng.uniform(0.0, 0.6, n_fp)])
    aps = np.array([ap_101(scores,
                           np.concatenate([iou >= t, np.zeros(n_fp, bool)]),
                           n_gt) for t in IOU_THRS])
    return aps.mean(), aps[0], aps[5]
```

식을 $$d$$ 에 대해 풀면 문턱 $$t$$ 를 통과하는 최대 이동량은 $$d\le s\,(1-\sqrt{2t/(1+t)})$$ 다. 박스 크기별 값은 다음과 같다.

```text
  size   IoU>=0.50   IoU>=0.75   IoU>=0.95
    12     2.20 px     0.89 px     0.15 px
    20     3.67 px     1.48 px     0.26 px
    32     5.87 px     2.37 px     0.41 px
    64    11.74 px     4.75 px     0.83 px
    96    17.62 px     7.12 px     1.24 px
```

허용 이동량은 $$s$$ 에 비례한다. 32픽셀 박스는 가로 · 세로 각 2.37픽셀 이동까지만 IoU 0.75 를 넘고, 12픽셀 박스는 0.89픽셀까지다.

### 3.3 같은 픽셀 오차가 AP 에 미치는 영향

`simulate` 는 다음을 가정한 합성 실험이다. 정답 2,000개마다 예측이 하나씩 있고, 예측의 중심은 가로와 세로로 각각 표준편차 $$\sigma$$ 픽셀의 정규분포 오차를 갖는다. 배경 오탐 400개를 더한다. 점수는 위치 오차와 무관하게 정답 쪽 예측은 0.3~1.0, 오탐은 0~0.6 의 균등분포에서 뽑는다. seed 는 $$\sigma$$ 마다 42 로 초기화한다. $$\sigma=2$$ 일 때 결과는 다음과 같다.

```text
  sigma size    AP    AP50   AP75
   2.0    16  0.297  0.820  0.137
   2.0    32  0.597  0.977  0.654
   2.0    64  0.792  0.975  0.964
   2.0   128  0.900  0.972  0.972
```

128픽셀 박스 대비 16픽셀 박스에서 AP 는 0.603, AP50 은 0.152 낮다. $$\sigma$$ 를 1 과 4 로 바꿔도 크기 순서는 같았다($$\sigma=4$$ 에서 16픽셀 0.062, 128픽셀 0.790).

이 결과는 오차가 픽셀 단위로 일정하다는 가정에 달려 있다. 오차가 박스 크기에 비례한다고 바꾸면($$\sigma=0.06s$$) AP 는 16픽셀 0.615, 128픽셀 0.609 로 거의 같아진다. 실험은 합성 박스만 썼다. 확인한 범위는 박스 16~128픽셀, $$\sigma$$ 1 · 2 · 4픽셀, 점수가 위치 오차와 무관한 조건이다. 이 범위에서 픽셀 단위 오차가 크기와 무관하면 작은 박스의 AP 가 AP50 보다 크게 내려간다.

## 4. 해양 드론 데이터셋 비교

익수자와 부유물을 드론에서 찍은 공개 데이터셋 세 가지를 비교한다. 값은 각 논문과 배포 페이지 표기이고, 라이선스는 2026-12-15 조회 값이다.

| 항목 | SeaDronesSee (객체 탐지 과제, 논문) | MOBDrone | AFO |
|---|---|---|---|
| 출처 | Varga 외(2022), WACV 2022 | Cafarelli 외(2022), ICIAP 2021 | 저자 Kaggle 배포 페이지 |
| 이미지 수 | 5,630장 (학습 2,975, 검증 859, 시험 1,796) | 126,170장 (동영상 클립 66개에서 30 FPS 추출) | 3,641장 (드론 동영상 50개에서 추출) |
| 주석 객체 수 | 논문에 탐지 과제 값 없음 | 181,689개 (person 113,408개) | 39,991개 |
| 클래스 | 6개 (swimmer, floater, life jacket, 배 위의 swimmer, 배 위의 floater, boat) | 5개 (person, boat, wood, life buoy, surfboard) | 6개 (human, wind/sup-board, boat, buoy, sailboat, kayak) |
| 촬영 드론 | 벤치마크 전체 기준 DJI Matrice 100 · Matrice 210 · Mavic 2 Pro, 고정익 Trinity F90+ | DJI Phantom 4 Pro V2 | 기종 표기 없음 |
| 촬영 고도 | 5~260 m | 10~60 m | 표기 없음 |
| 카메라 각도 | 0~90도 (90도가 수직 하방) | 90도, 일부 45도 | 표기 없음 |
| 이미지 크기 | 너비 3,840~5,456 픽셀 | 4K 촬영 후 1080p 로 변환 | 1,280x720 ~ 3,840x2,160 |
| 시험셋 정답 | 비공개, 평가 서버 채점 | 공개 (Zenodo 표기 학습 88,568장, 시험 37,604장) | 공개 (시험셋은 학습 · 검증에 쓰지 않은 동영상 9개) |
| 라이선스 | CC0 1.0 (공식 저장소 표기) | CC BY 4.0 (Zenodo 표기) | CC BY-NC-SA 3.0 IGO (Kaggle 표기) |

표를 읽을 때 주의할 점이 넷 있다.

- SeaDronesSee 공식 저장소에는 논문과 분할이 다른 객체 탐지 v2(학습 8,930장, 검증 1,547장, 시험 3,750장)가 따로 있다.
- MOBDrone 의 Zenodo 표기 분할을 더하면 126,172장으로, 같은 페이지의 총계 126,170장보다 2장 많다. 논문에는 분할 크기가 없다.
- MOBDrone 의 126,170장은 동영상의 연속 프레임이다. SeaDronesSee 논문은 학습셋과 시험셋에 이어진 프레임이 함께 들어가지 않도록 동영상에서 10프레임마다 한 장만 넣었다고 적는다. 이 글은 두 데이터셋의 이미지 수를 같은 단위로 비교할 수 없다고 본다.
- AFO 의 Kaggle 페이지는 3,641장을 배포한다고 적고, 논문 표기는 3,647장이라고 함께 적는다.

참고 자료의 세 데이터셋 문서에는 객체 크기 분포(픽셀) 수치가 없다.

## 5. 평가 지표와 리더보드 기준

SeaDronesSee 논문은 탐지 지표로 COCO 방식 AP, AP50, AP75, AR1, AR10 을 쓰고, 클래스별 AP50 과 고도 · 각도 구간별 AP50 을 함께 싣는다.

리더보드는 MaCVi 사이트에 있다. 객체 탐지 v2 리더보드의 지표 열은 AP, AP50, AP75, AR1, AR10 이고 기본 정렬은 IoU 0.50~0.95 평균 AP 다. AP_small 열은 없다. 2026-12-15 조회 시점에 정렬 1위 제출은 AP 0.6207, AP50 0.9094 로 차이가 약 0.29 다. 이 글은 이 차이를 3.3절 계산과 같은 방향으로 보지만, 원인을 리더보드 값만으로 가릴 수는 없다.

MOBDrone 논문은 mAP@[0.50:0.95] 와 AP50 을 함께 보고하고, 이 과제에서는 AP50 이 가장 의미 있는 지표라고 적는다. 논문이 든 이유는 객체 위치를 정밀하게 맞추는 일이 이 과제에서 결정적이지 않다는 점이다.

두 논문의 기준 탐지기 수치는 다음과 같다. 학습 조건이 달라 두 표를 서로 비교할 수 없다. SeaDronesSee 기준 탐지기는 이 데이터셋의 학습셋으로 학습했다. MOBDrone 기준 탐지기는 COCO 로 학습한 가중치를 미세조정 없이 쓰고 person 예측만 남겨 데이터셋 전체에서 평가했다.

| SeaDronesSee 논문 Table 4 (논문 발표값, 시험셋, %) | AP | AP50 |
|---|---|---|
| Faster R-CNN ResNeXt-101-FPN | 30.4 | 54.7 |
| CenterNet-Hourglass104 | 25.6 | 50.3 |
| EfficientDet-D0 | 20.8 | 37.1 |

표는 논문의 기준 탐지기 6개 중 3개다. AP 가 가장 높은 Faster R-CNN ResNeXt-101-FPN 의 클래스별 AP50 은 6개 클래스 중 4개가 boat 96.7, floater 82.4, swimmer 78.1, life jacket 0.6 이다.

| MOBDrone 논문 Table 3 (논문 발표값, person, COCO 가중치 그대로, 0~1) | mAP@[0.50:0.95] | AP50 |
|---|---|---|
| VarifocalNet | 0.144 | 0.378 |
| TOOD | 0.116 | 0.314 |
| Faster R-CNN | 0.041 | 0.126 |

표는 논문의 탐지기 9개 중 3개다. MOBDrone 논문 Table 4 는 고도 6개 구간의 AP50 을 싣는다. VarifocalNet 은 10 m 0.973, 30 m 0.400, 40 m 0.540, 60 m 0.205 다(6개 중 4개). 논문은 고도가 높아질수록 성능이 대체로 떨어진다고 적고, 표에서 40 m 는 30 m 보다 높다.

## 6. 소형 객체 대응 기법과 논문 발표 수치

### 6.1 타일 추론 (SAHI)

Akyon 외(2022)의 SAHI 는 입력 이미지를 겹치는 조각으로 잘라 조각마다 탐지기를 실행하고, 결과를 원래 좌표로 옮겨 NMS 로 합친다. 큰 객체를 위해 원본 이미지 전체에 대한 추론(FI)을 더할 수 있다. 논문 실험은 VisDrone 에서 640x640 조각, 25% 겹침(PO), NMS 문턱 0.5 를 썼다. 조각 단위 미세조정(SF)은 학습 이미지도 조각으로 잘라 학습에 넣는다. 논문은 COCO 평가 방식을 따르되 AP50 을 보고한다.

| SAHI 논문 Table 1 (논문 발표값, VisDrone19-Detection test-dev) | AP50 | 소형 AP50 (원문 AP50s) | 대형 AP50 (원문 AP50l) |
|---|---|---|---|
| FCOS, 전체 추론(FI)만 | 25.8 | 14.2 | 45.1 |
| FCOS, SAHI+FI+PO | 31.0 | 19.8 | 49.0 |
| FCOS, SF+SAHI+FI+PO | 38.5 | 25.9 | 59.8 |
| TOOD, 전체 추론(FI)만 | 29.4 | 18.1 | 50.0 |
| TOOD, SAHI+FI+PO | 34.7 | 23.8 | 50.3 |
| TOOD, SF+SAHI+FI+PO | 43.5 | 31.7 | 65.4 |

표는 Table 1 의 20개 설정 중 6개다. 같은 표에서 VFNet 은 FI 없이 SAHI+PO 만 쓰면 대형 AP50 이 47.5 에서 45.5 로 내려간다. 논문은 조각이 작으면 큰 객체가 조각 안에 다 들어오지 않을 수 있다고 적는다. VisDrone 은 도로 장면 드론 이미지다. 해상 데이터셋에서의 효과는 이 논문에 없다.

### 6.2 FPN 계열

Lin 외(2017)의 FPN 은 백본의 여러 단계 특징 맵(스트라이드 4~32)을 쓴다. 해상도가 낮은 상위 맵을 2배씩 키워 하위 맵과 더하는 하향 경로와 측면 연결로 피라미드를 만든다. FPN 논문 Table 3(COCO minival, Faster R-CNN, ResNet-50)에서 conv4 단일 맵 기준은 AP 31.6, AP_small(원문 APs) 13.2 이고 FPN 은 AP 33.9, AP_small 17.8 이다. 같은 표에서 대형 객체 AP 는 47.1 에서 45.8 로 내려간다. SeaDronesSee 논문의 기준 탐지기 6개 가운데 Faster R-CNN 두 개(ResNeXt-101-FPN, ResNet-50-FPN)는 FPN 백본이다.

### 6.3 데이터 증강

Kisantal 외(2019)는 COCO 와 Mask R-CNN 으로 두 가지를 시험했다. 소형 객체가 있는 이미지를 학습에서 더 자주 뽑는 과표집, 그리고 소형 객체를 잘라 같은 이미지의 다른 자리에 붙여 넣는 복사 붙여넣기다. 논문 Table 3, 4 에서 소형 객체 탐지 AP 는 기준 0.167, 3배 과표집 0.177, 원본과 증강본을 함께 쓴 설정(원문 original+aug) 0.179 다. 이 설정에서 대형 객체 탐지 AP 는 0.393 에서 0.386 으로 내려간다. 논문은 이를 소형과 대형 사이의 절충이라고 적는다.

### 6.4 고해상도 입력

SAHI 논문은 고해상도 학습이 계산량과 메모리 요구를 키운다고 적는다. 입력 해상도별 AP 를 해상 데이터셋에서 비교한 수치는 참고 자료에 없다.

6.1~6.3절의 수치에는 공통점이 하나 있다. 소형 객체 지표가 오른 설정 일부에서 대형 객체 지표가 내렸다(VFNet 의 SAHI+PO, FPN Table 3, original+aug). 이 글은 이를 소형 객체 대응 기법을 평가할 때 크기 구간별 지표를 함께 보아야 하는 근거로 본다.

## 7. 해상 환경 고유 요인

SeaDronesSee 논문 4절은 해상 이미지의 어려움을 이렇게 적는다. 반사 영역과 그림자가 오탐이나 미탐을 만들 수 있다. 사람이 파도나 물거품에 가려 거의 보이지 않을 수 있다. 카메라 각도가 낮으면 픽셀 밀도가 매우 낮은 영역이 생겨 탐지에 맞지 않는다. 논문은 다중분광 이미지 432장도 함께 싣고, 근적외선과 레드엣지 같은 파장이 객체를 물 배경과 구분해 준다고 적는다.

MOBDrone 논문은 분류 오류를 수치로 보여 준다. Fig. 1 설명은 바위 같은 배경 물체가 오탐을 자주 만든다고 적는다. Table 5 에서 VarifocalNet 은 정답 person 의 81.8% 에 박스를 냈고, 정답 person 가운데 person 으로 맞게 분류한 비율은 28.5% 였다. 그 차이는 bird, airplane, kite 같은 COCO 의 다른 클래스로 분류됐다. COCO 가중치를 그대로 쓴 조건의 결과다.

반사광, 파도, 가림 각각이 AP 를 얼마나 낮추는지 분리해 잰 수치는 두 논문에 없다. 이 글은 해상 탐지기를 평가할 때 전체 AP 하나 대신 고도, 각도, 클래스로 나눈 값을 함께 요구해야 한다고 본다. 근거는 5절의 고도별, 클래스별 편차다.

## 8. AI와 사람의 역할

AI 에이전트는 논문과 저장소, 배포 페이지를 찾아 열고 표의 값을 뽑았으며, 3절의 예제 코드를 작성해 실행했다. 사람은 표의 값을 원문과 대조하고, 페이지마다 다른 값(AFO 이미지 수, MOBDrone 분할 합)을 어떻게 적을지 판단해야 한다.

글 밖에 남는 일도 있다. 라이선스는 사용 전에 배포 페이지에서 다시 확인한다. 6절 수치는 도로 장면 이미지와 COCO 에서 나온 값이어서, 해상 이미지에서의 효과는 대상 데이터의 시험셋으로 직접 재야 한다. 놓친 익수자와 오경보의 비용 비중, 점수 문턱은 운용 주체가 정한다.

## 참고 자료

- Varga, L. A., Kiefer, B., Messmer, M., & Zell, A. (2022). SeaDronesSee: A Maritime Benchmark for Detecting Humans in Open Water. WACV 2022. https://arxiv.org/abs/2105.01922
- SeaDronesSee 공식 저장소 (2026-12-15 조회). https://github.com/Ben93kie/SeaDronesSee
- MaCVi, SeaDronesSee Object Detection v2 리더보드 (2026-12-15 조회). https://macvi.org/leaderboard/airborne/seadronessee/object-detection-v2
- Cafarelli, D. 외 (2022). MOBDrone: a Drone Video Dataset for Man OverBoard Rescue. ICIAP 2021. https://arxiv.org/abs/2203.07973
- MOBDrone 데이터셋 Zenodo 레코드 v1.0.0 (2026-12-15 조회). https://zenodo.org/records/5996890
- AFO - Aerial dataset of floating objects, 저자 Kaggle 배포 페이지 (2026-12-15 조회). https://www.kaggle.com/datasets/jangsienicajzkowy/afo-aerial-dataset-of-floating-objects
- Akyon, F. C., Altinuc, S. O., & Temizel, A. (2022). Slicing Aided Hyper Inference and Fine-tuning for Small Object Detection. ICIP 2022. https://arxiv.org/abs/2202.06934
- COCO Detection Evaluation 문서. https://cocodataset.org/#detection-eval (원본 파일 https://github.com/cocodataset/cocodataset.github.io/blob/master/dataset/detection-eval.htm)
- pycocotools cocoeval.py. https://github.com/cocodataset/cocoapi/blob/master/PythonAPI/pycocotools/cocoeval.py
- Cheng, G. 외 (2023). Towards Large-Scale Small Object Detection: Survey and Benchmarks. IEEE TPAMI 45(11). https://arxiv.org/abs/2207.14096
- Kisantal, M. 외 (2019). Augmentation for small object detection. https://arxiv.org/abs/1902.07296
- Lin, T.-Y. 외 (2017). Feature Pyramid Networks for Object Detection. https://arxiv.org/abs/1612.03144
