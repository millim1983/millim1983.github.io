# evidence - r-05-maritime-small-object-detection

열람일: 1차 2026-12-07, 재대조 2026-12-15 (S1, S2, S3, M1, M2, A1, K1, C1 을 다시 열어 표 칸을 대조). 논문 본문은 ar5iv HTML 판으로 열었다.
열람 방식의 한계: 페이지를 변환한 텍스트에서 값을 뽑았다. 원문 PDF 의 표를 눈으로 대조한 것은 아니다. 발행 전 사람이 표 수치를 PDF 와 한 번 대조할 것.

## 출처 목록

| # | 구분 | 제목 | URL |
|---|---|---|---|
| S1 | 논문 | Varga 외, SeaDronesSee (WACV 2022) | https://arxiv.org/abs/2105.01922 (본문 https://ar5iv.labs.arxiv.org/html/2105.01922) |
| S2 | 공식 저장소 | SeaDronesSee GitHub README | https://github.com/Ben93kie/SeaDronesSee |
| S3 | 리더보드 | MaCVi SeaDronesSee Object Detection v2 | https://macvi.org/leaderboard/airborne/seadronessee/object-detection-v2 |
| M1 | 논문 | Cafarelli 외, MOBDrone (ICIAP 2021, arXiv 2022) | https://arxiv.org/abs/2203.07973 (본문 ar5iv) |
| M2 | 배포 페이지 | MOBDrone Zenodo 레코드 v1.0.0 | https://zenodo.org/records/5996890 |
| A1 | 배포 페이지 | AFO 저자 Kaggle 페이지 (API 메타데이터로 열람) | https://www.kaggle.com/datasets/jangsienicajzkowy/afo-aerial-dataset-of-floating-objects |
| H1 | 논문 | Akyon 외, SAHI (ICIP 2022) | https://arxiv.org/abs/2202.06934 (본문 ar5iv) |
| C1 | 공식 문서 | COCO Detection Evaluation | https://cocodataset.org/#detection-eval (원본 detection-eval.htm, GitHub) |
| C2 | 공식 코드 | pycocotools cocoeval.py | https://github.com/cocodataset/cocoapi/blob/master/PythonAPI/pycocotools/cocoeval.py |
| V1 | 서베이 | Cheng 외, Towards Large-Scale Small Object Detection (TPAMI 2023) | https://arxiv.org/abs/2207.14096 (본문 ar5iv, 앞 100,000자만 열람) |
| K1 | 논문 | Kisantal 외, Augmentation for small object detection (2019) | https://arxiv.org/abs/1902.07296 (본문 ar5iv) |
| F1 | 논문 | Lin 외, Feature Pyramid Networks (2017) | https://arxiv.org/abs/1612.03144 (본문 ar5iv) |

## 1절 · 2절

| 본문 주장 | 출처 | 원문 위치 · 문자열 |
|---|---|---|
| small 은 면적 32² 미만, medium 은 32²~96², large 는 96² 초과 | C1 | "area < 32²", "32² < area < 96²", "area > 96²" |
| SODA Small 은 1,024 픽셀 이하, eS (0,144], rS (144,400], gS (400,1024] | V1 | SODA 정의 절. 한 변 12 · 20 · 32 는 제곱근을 이 글에서 계산 |
| 소형 객체 수 41.43%, 포함 이미지 51.82%, 면적 1.23% | K1 | Table 2, 3.3절 |
| 양성 앵커 중 소형 29.96%, 최대 IoU 평균 0.29 / 0.57 / 0.66 | K1 | 3.3절 "only 29.96% of positively matched anchors", "average max IoU for small objects is only 0.29" |
| 어려움 네 가지 | V1 | information loss, noisy feature representation, low tolerance for bounding box perturbation, inadequate samples |

## 3절

| 본문 주장 | 출처 | 원문 위치 · 문자열 |
|---|---|---|
| IoU 문턱 10개(0.50:0.05:0.95), 재현율 101점 | C2 | setDetParams iouThrs, recThrs |
| 정밀도를 증가하지 않게 고친 뒤 searchsorted 로 읽음 | C2 | accumulate() 의 역방향 루프, np.searchsorted(rc, p.recThrs, side='left') |
| AP 는 클래스 평균, 이미지당 상위 100개 | C1 | 주 2 "AP is averaged over all categories", 주 6 "at most 100 top-scoring detections per image" |
| Fig. 1 값 32.5% / 56.6% / 71.8% (20, 40, 70 박스, 6픽셀 대각 이동) | V1 | Fig. 1 설명 |
| 3.2 · 3.3절 수치 전부 | example.py | 같은 폴더 example.py 실행 출력 [A]~[D]. Python 3.14.0, NumPy 2.3.5 |

Fig. 1 의 「6픽셀 대각 이동」을 가로 · 세로 각 6픽셀로 읽으면 식의 값(0.325, 0.566, 0.718)과 일치한다. 이 읽기는 값 일치로 확인한 것이다.

## 4절 데이터셋 표 (칸별)

| 칸 | 값 | 출처 | 원문 위치 · 문자열 |
|---|---|---|---|
| SDS 이미지 수 | 5,630 (2,975 / 859 / 1,796) | S1 | 4.1절 "There are 5,630 images (training: 2,975; validation: 859; testing: 1,796)." |
| SDS 주석 객체 수 | 논문에 값 없음 | S1 | 4.1절은 Figure 3 분포만 가리킴. 403,192 는 다중 객체 추적(4.3절) 값이라 쓰지 않음 |
| SDS 클래스 | 6개 | S1 | 3.2절 swimmer, floater, life jacket, swimmer†, floater†, boat |
| SDS 촬영 드론 | Matrice 100, Matrice 210, Mavic 2 Pro, Trinity F90+ | S1 | 3절 "DJI Matrice 100, DJI Matrice 210, DJI Mavic 2 Pro, and a Quantum Systems Trinity F90+." 벤치마크 전체 기준(탐지 과제만의 기종 구분은 논문에 없음). 셀에 「벤치마크 전체 기준」 표기 |
| SDS 고도 | 5~260 m | S1 | Table 1 객체 탐지 행 "5-260 m" (추적 행은 5-150 m) |
| SDS 각도 | 0~90도 | S1 | Table 1 객체 탐지 행, 3.1절 90도가 수직 하방 |
| SDS 이미지 크기 | 너비 3,840~5,456 | S1 | Table 1 객체 탐지 행 "3,840-5,456" |
| SDS 시험셋 정답 | 비공개, 서버 채점 | S1, S2 | 시험셋 주석 미공개, 평가 서버 |
| SDS 라이선스 | CC0 1.0 | S2 | "Code is MIT license, dataset is Creative Commons CC0 1.0 Universal (CC0 1.0)." (2026-12-15) |
| SDS v2 분할 | 8,930 / 1,547 / 3,750 | S2 | "Object Detection v2: 8,930 train images, 1,547 validation images, 3,750 testing images" |
| MOB 이미지 수 | 126,170, 클립 66, 30 FPS | M1, M2 | M1 3절 · Table 1, M2 "126,170 frames extracted from 66 video clips". M1 Table 1 고도별 합 126,170 일치 |
| MOB 주석 객체 수 | 181,689 (person 113,408) | M1 | Table 2 |
| MOB 클래스 | 5개 | M1 | 3절 person, boat, surfboard, wood, life_buoy |
| MOB 촬영 드론 | DJI Phantom 4 Pro V2 | M1 | 3절 Data Collection |
| MOB 고도 | 10~60 m | M1, M2 | "10 to 60 meters above the mean sea level" |
| MOB 각도 | 90도, 일부 45도 | M1 | "The camera angle was perpendicular to the water (90°)", "a small set of shots where a 45° angle was used" |
| MOB 이미지 크기 | 4K 촬영 후 1080p | M1 | 3절 Data Curation |
| MOB 분할 | 학습 88,568, 시험 37,604 | M2 | "(total: 88,568 images)", "(total: 37,604 images)". 합 126,172 로 총계와 2장 차이. 원문 그대로이며 본문에 차이를 밝힘. M1 에는 분할 크기 없음 |
| MOB 라이선스 | CC BY 4.0 | M2 | "Creative Commons Attribution 4.0 International" (2026-12-15) |
| AFO 이미지 수 | 3,641, 동영상 50 | A1 | "3,641 images extracted from 50 drone videos". 같은 페이지가 논문 표기 3,647 을 함께 언급 |
| AFO 주석 객체 수 · 클래스 | 39,991, 6개 | A1 | "39,991 annotated objects in 6 classes", "human, wind/sup-board, boat, buoy, sailboat, kayak" |
| AFO 드론 · 고도 · 각도 | 표기 없음 | A1 | 페이지에 기종 · 고도 · 각도 없음 |
| AFO 이미지 크기 | 1,280x720 ~ 3,840x2,160 | A1 | "1280×720 to 3840×2160" |
| AFO 시험셋 | 동영상 9개 | A1 | "the test set is built from nine videos not used in training or validation" |
| AFO 라이선스 | CC BY-NC-SA 3.0 IGO | A1 | "Attribution-NonCommercial-ShareAlike 3.0 IGO" (2026-12-15) |
| 10프레임마다 한 장, 목적 | - | S1 | 3.3절 "add every 10-th frame", "to avoid having subsequent frames in the training and testing set" |

## 5절

| 본문 주장 | 출처 | 원문 위치 |
|---|---|---|
| SDS 지표 AP, AP50, AP75, AR1, AR10, 클래스 · 고도 · 각도별 AP50 | S1, S2 | 5.1절, Table 4~6. S2 "AP50:0.05:95, AP50, AP75, AR1, AR10" |
| 리더보드 열, 기본 정렬 AP, AP_small 열 없음, 1위 0.6207 / 0.9094 | S3 | 2026-12-07, 2026-12-15 두 번 같은 값. 열 이름은 원문 AP95 (0.50:0.05:0.95 평균) |
| MOBDrone AP50 이 가장 의미 있는 지표 | M1 | 4절 "We deem that the most significant metrics in our scenario is the AP50", "it is not crucial to precisely localize instances" |
| SDS Table 4: 30.4/54.7, 25.6/50.3, 20.8/37.1 (6개 중 3개) | S1 | Table 4. 나머지 ResNet-50-FPN 14.2/30.1, CenterNet-ResNet101 15.1/36.4, CenterNet-ResNet18 9.9/21.8 |
| 클래스별 AP50 boat 96.7, floater 82.4, swimmer 78.1, life jacket 0.6 (6개 중 4개) | S1 | Table 4. 나머지 swimmer† 25.9, floater† 44.3 |
| MOB Table 3: 0.144/0.378, 0.116/0.314, 0.041/0.126 (9개 중 3개) | M1 | Table 3 |
| MOB 평가 조건 (COCO 가중치, person 만, 데이터셋 전체) | M1 | 4절 |
| MOB Table 4 VarifocalNet 0.973, 0.400, 0.540, 0.205 (6개 중 4개) | M1 | Table 4. 20 m 0.771, 50 m 0.241. "in general, performances decrease with increasing altitude" |

## 6절

| 본문 주장 | 출처 | 원문 위치 |
|---|---|---|
| SAHI 절차, 640x640, 25% 겹침, NMS 0.5, SF | H1 | 3절, 4절 |
| Table 1 여섯 행, VFNet 47.5 → 45.5 | H1 | Table 1 (2026-12-07 두 번 대조) |
| 조각이 작으면 큰 객체가 다 들어오지 않을 수 있음 | H1 | 3절 |
| 고해상도 학습의 계산량 · 메모리 | H1 | 5절 |
| FPN 구조, 스트라이드 4~32 | F1 | 3절 |
| FPN Table 3: 31.6/13.2/47.1 → 33.9/17.8/45.8 | F1 | Table 3 (a), (c), COCO minival, ResNet-50 |
| 증강 0.167, 0.177, 0.179, 대형 0.393 → 0.386, original+aug | K1 | Table 3, 4. "trade-off between the quality of predictions for small and large objects" |

## 7절

| 본문 주장 | 출처 | 원문 위치 |
|---|---|---|
| 반사 영역 · 그림자, 파도 · 물거품 가림 | S1 | 4절 "Reflective regions and shadows resulting from different cardinal points", "people may be hardly visible or occluded by waves or sea foam" |
| 낮은 각도의 픽셀 밀도 | S1 | 4.1절 "acute angles yield image areas with tiny pixel density, which is unsuitable for object detection" |
| 다중분광 432장, 물 배경과 구분 | S1 | 4.4절 432 images, "capture wavelengths, which set apart objects from the water background" |
| 바위 오탐 | M1 | Fig. 1 설명 "interfering objects in the background, such as rocks, often trigger false positive detections" |
| dR 0.818, TPR 0.285, bird · airplane · kite | M1 | Table 5. 분모는 모두 정답 person 수. dTPR bird 0.266, airplane 0.190, kite 0.067, other 0.012 |

## 원문끼리 어긋난 값 (본문 처리)

- MOBDrone Zenodo: 총계 126,170 과 분할 합 126,172. 본문에 차이를 밝힘.
- AFO 이미지 수: Kaggle 3,641, 논문 표기 3,647 (Hugging Face 미러 카드도 3,647). 본문은 Kaggle 값을 쓰고 차이를 밝힘.
- SeaDronesSee 저장소 README 는 논문판 분할을 "5,630 train images, 859 validation images, 1,796 testing images" 로 적는다. 논문 4.1절은 5,630 이 합계다(2,975 + 859 + 1,796 = 5,630). 본문은 논문 값을 썼다.
- SAHI: 본문 4절의 증가폭(FCOS 6.8%, TOOD 누적 14.5%)과 Table 1 차이(FCOS 25.8 → 31.0 은 5.2, TOOD 29.4 → 43.5 는 14.1)가 다르다. 본문에는 표 값만 싣고 증가폭 문장은 뺐다.

## 확인하지 못해 뺀 주장

- AFO 논문(Gasienica-Jozkowy 외 2021, ICA 28(3)) 본문: 출판사 페이지 403 으로 열지 못함. 논문의 앙상블 AP(초록의 82% 이상), 촬영 고도 · 기종은 싣지 않음.
- SeaDronesSee 객체 탐지 과제의 주석 객체 수, 객체 크기 분포(픽셀), 기준 탐지기 입력 해상도(부록).
- SeaDronesSee v2 의 클래스 목록, 옛 평가 서버(seadronessee.cs.uni-tuebingen.de, 접속 거부).
- 입력 해상도별 AP 비교 수치, 해상 데이터셋에서의 SAHI · FPN · 증강 효과 수치.
- 반사광 · 파도 · 가림 요인별 AP 하락폭.
- COCO 객체의 약 41% / 34% / 24% 구간 비중(C1 주 4): 12-15 재열람에서 수치 문자열을 다시 확인하지 못해 뺌. K1 의 41.43% 로 대체.
- FPN 의 학회명(CVPR 2017): 연 페이지에 표기가 없어 참고 자료에서 뺌.
- WiderFace 길이 기준(10~50 픽셀): 분량 조정으로 뺌.
