# evidence: dt-01-ocean-digital-twin-architecture

열람일: 2026-12-01 (전 출처 공통). 웹 자료는 해당 페이지를 직접 열람. ISO 23247-2 는 공개 미리보기 PDF 를 내려받아 PyMuPDF 로 텍스트 추출 후 읽음.
내부 근거(읽기 전용) : `C:\Users\kbj\OneDrive\바탕 화면\클로드와 디지털트윈\` 의 조사보고서 v1, 구현방법론 v2, 절차서 01·02·04·05, NOTES.md. 지역명·사업명은 본문에서 일반화.

## 출처 목록

| # | 제목 | 저자/기관 | 연도 | URL | 읽은 위치 |
|---|---|---|---|---|---|
| S1 | OpenDrift v1.0: a generic framework for trajectory modelling | Dagestad, Röhrs, Breivik, Ådlandsvik (GMD 11, 1405-1420) | 2018 | https://gmd.copernicus.org/articles/11/1405/2018/ | Abstract 및 본문 소개(일일 운영, 수백만 입자, 강제장 출처, 역추적) |
| S2 | OpenDrift Leeway API | OpenDrift | - | https://opendrift.github.io/autoapi/opendrift/models/leeway/index.html | 모듈 설명, OBJECTPROP.DAT, list_object_categories |
| S3 | Application of OpenDrift-based trajectory prediction for maritime SAR: South Sea of Korea | Kim J.-C. 외 (Frontiers in Marine Science) | 2026 | https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2026.1852504/full | 2.3, 3.4.2, 3.4.3, 3.4.4, Table 5, Table 8, Table 10, 지표 정의 |
| S4 | Water System in Unreal Engine | Epic Games | - | https://dev.epicgames.com/documentation/en-us/unreal-engine/water-system-in-unreal-engine | 개요(스플라인, Landscape 연동, Buoyancy Component) |
| S5 | Simulating Waves Using the Water Waves Asset | Epic Games | - | https://dev.epicgames.com/documentation/unreal-engine/simulating-waves-using-the-water-waves-asset-in-unreal-engine | Gerstner 단일 모델 문장, 파라미터 |
| S6 | Water Buoyancy Component | Epic Games | - | https://dev.epicgames.com/documentation/unreal-engine/water-buoyancy-component-in-unreal-engine | pontoon 근사, 저비용, Mass, River forces |
| S7 | Remote Control for Unreal Engine | Epic Games | - | https://dev.epicgames.com/documentation/en-us/unreal-engine/remote-control-for-unreal-engine | Beta 표기, 패키지 빌드 플래그 |
| S8 | Remote Control Quick Start | Epic Games | - | https://dev.epicgames.com/documentation/en-us/unreal-engine/remote-control-quick-start-for-unreal-engine | Prerequisites (HTTP 30010) |
| S9 | Remote Control API HTTP Reference | Epic Games | - | https://dev.epicgames.com/documentation/en-us/unreal-engine/remote-control-api-http-reference-for-unreal-engine | PUT remote/object/call |
| S10 | Remote Control API WebSocket Reference | Epic Games | - | https://dev.epicgames.com/documentation/en-us/unreal-engine/remote-control-api-websocket-reference-for-unreal-engine | 기본 포트 30020, MessageName http |
| S11 | Cesium for Unreal Quickstart | Cesium | - | https://cesium.com/learn/unreal/unreal-quickstart/ | CesiumGeoreference 원점 위경도·높이 |
| S12 | ACesiumGeoreference Class Reference | Cesium | - | https://cesium.com/learn/cesium-unreal/ref-doc/classACesiumGeoreference.html | 클래스 설명, ECEF/WGS84, TransformLongitudeLatitudeHeightPositionToUnreal, OriginPlacement |
| S13 | ISO 23247-2:2021 Reference architecture (공개 미리보기) | ISO | 2021 | https://cdn.standards.iteh.ai/samples/78743/024341895c784ad18c5f6361d5ae074e/ISO-23247-2-2021.pdf | 서문(4부 구성, 타 분야 표준), 1 Scope, 3.1~3.7, 5.2.1 |
| S14 | MQTT Version 5.0 | OASIS | 2019 | https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html | Abstract (발행/구독, QoS 3단계) |
| L1 | 해양디지털트윈_구현방법론_v2.docx | 내부 | 2026-07 | 로컬 | 3.2(연안 파라미터 적응), 5.1~5.3(분산 구성·코드), 8장(가정 시나리오) |
| L2 | 해양DT_절차서_04, 05 | 내부 | 2026-07 | 로컬 | 4.2~4.5, 4.1~4.5 |
| L3 | NOTES.md | 내부 | 2026-09~12 | 로컬 | 지형 데이터(정사영상 GSD 0.25m, EPSG:5186, 공개 DEM), 3D 타일 오프라인 패키지 불가 판단 |
| I1 | 시뮬레이션 화면 캡처 2장 | 작성자 UE5 프로젝트 | 2026-08 | `E:\making3d\DigitalTwin 5.8\중간산출물 캡쳐\` → `assets/img/dt-01/` | 뷰포트 크롭, 수치는 가상값 |

## 본문 주장별 근거

| 절 | 주장 | 근거 |
|---|---|---|
| 1 | 부표 탑재 센서(카메라, 수온, 파고, 유속, GPS), 설치 전 시뮬레이터로 반복 시험 | L1 0장, 조사보고서 1장 |
| 2 | Water 플러그인 스플라인 기반, Landscape 연동 | S4 |
| 2 | 엔진 기본 파도 모델은 Gerstner 하나 | S5 "Unreal Engine only provides the Gerstner wave simulation model." |
| 2 | Buoyancy 는 구(pontoon) 부피 근사, 저비용, 다수 물체 | S6 |
| 2 | River 수역 downstream push, shore push, Max Water Force | S6 |
| 3.1 | 노르웨이 기상청 개발, 비상대응 모델링 일일 운영, 유류·SAR·표류 선박 | S1 |
| 3.1 | 노트북에서 수백만 입자 | S1 Abstract |
| 3.1 | 강제장을 모델 출력, 관측값, 사전값에서 수용 | S1 |
| 3.1 | reader(강제장 입력 모듈) 용어, reader_netCDF_CF_generic | L1 3.5 코드, L2 절차서 04 4.1 (OpenDrift 패키지 모듈명) |
| 2, 3.2 | Leeway 입력 3종(주변 해류, 바람 벡터, 물체별 표류 특성), USCG SAR 모델, OBJECTPROP.DAT, list_object_categories | S2 "Advects a particle ... with the ambient current and as a function of the wind vector" |
| 3.2 | 마네킹(manikin) 표류 실험, 2023~2024 19회 투하, GPS 1Hz | S3 Table 4 및 3장 |
| 3.2 | DWL/CWL 기울기·Sy/x 표, 논문이 y절편 0 으로 고정 | S3 Table 5 및 각주, 본문(Allen 2005 준용) |
| 3.2 | 미착용 DWL 기울기 약 2배 | S3 Table 5 (1.51 / 0.77 = 1.96) 계산 |
| 3.3 | 역추적 = 변위 벡터 부호 반전 + 음의 시간 스텝 | S1 |
| 3.3 | 논문 설정 스텝 600초, 예측 12시간 | S3 3.4.4, Table 8 |
| 3.3 | 스텝 10~60초, 지평 10분~2시간 (착수용 예시값으로 둘 수 있다) | L1 3.2 표 (착수용 예시값) |
| 4 | 몬테카를로 다중 입자, 가우시안 섭동 | S3 |
| 4 | 위치 오차 0.5해리의 가우시안 분포 입자 10,000개, 바람 0.5kt, 해류 0.2kt | S3 3.4.2, 3.4.3 (IAMSAR 준용 표현은 본문에서 삭제) |
| 4 | 검색 영역 = 입자 분포 외곽 convex hull, 화면 표시는 등가 반경 | S3 (convex hull), 등가 반경(Req)은 S3 Table 10 열 |
| 4 | RMSE, LPC, NCLS, CER 정의 | S3 |
| 4 | 241건, RMSE 3.33km, LPC 78.5% | S3 Table 8 |
| 4 | IAMSAR 매뉴얼 방식 검색 영역 = 50% 확률 반경의 원 | S3 |
| 4 | 검색 면적 85.2 vs 536.3km², CER 0.982 vs 0.186 (%/km²), IAMSAR LPC 99.47% | S3 Table 10 및 본문 |
| 4 | CER 이 78.5/85.2(약 0.92)와 다름, 식 32 미확인 | 계산. S3 식 32 는 열람 텍스트에 보이지 않아 미확인으로 본문 표기 |
| 4 | 표준오차 1/√N, 입자 수 2,000/5,000/10,000 단계는 예시 | 일반 통계 원리, L1 3.2 (입자 2,000~10,000) |
| 5 | Remote Control = 엔진 내부 웹서버가 HTTP·WebSocket 처리, HTTP 30010 | S7, S8 |
| 5 | WebSocket 30020, MessageName http + Url/Verb/Body | S10 |
| 5 | PUT /remote/object/call, objectPath/functionName/parameters | S9 |
| 5 | Beta, 패키지·-game 에서 기본 비활성, -RCWebControlEnable | S7 |
| 5 | MQTT 발행/구독, QoS 3단계 | S14 |
| 5 | 토픽 규약 buoy/07/current 등, 재예측 주기 수십 초, 엔진 보간 | L1 5.2~5.3, L2 절차서 05 4.3~4.5 |
| 5 | 0.42m/s(가정) → 1분 약 25m | 계산, 가정값은 L1 8장 |
| 6 | CesiumGeoreference, ECEF/WGS84, 원점 위경도·높이, 변환 함수 | S11, S12 |
| 6 | 원점 배치로 정점 떨림(jitter) 회피 | S12 OriginPlacement |
| 6 | 정사영상 GSD 0.25m, EPSG:5186, 공개 DEM | L3 |
| 6 | 3D 타일 스트리밍은 오프라인 배포본에 넣기 어렵다 | L3 의 판단. 1차 자료 미확인이라 본문에 「판단, 1차 자료로 확인한 제약 아님」으로 표기 |
| 7 | ISO 23247 4부 구성, Part 2 범위, 4개 영역, 관측 영역은 프레임워크 밖, 3개 영역으로 구현 | S13 서문, 1, 5.2.1 |
| 7 | 디지털트윈 영역 정의(시각화, 동기화, 이력, 분석, 시뮬레이션, 최적화) | S13 3.4 |
| 7 | 타 분야는 다른 표준(ISO 15926, ISO 16739) 사용 가능 | S13 서문 |
| 7 | 해양 구성 ↔ 영역 대응표 | 이 글의 분석(표준 원문 아님, 본문에 「이 글에서 대응시켜 본」으로 표기) |
| 8 | 유속 0.42m/s, 풍속 6m/s, 입자 5,000, 30분, 1.4km, 18m/s, 78초, 33m | L1 8장 가정 시나리오 (본문에 가정으로 표기) |
| 8 | 설치 전 검증의 진실값 = 시뮬레이터가 별도 잡음으로 만든 가상 표류 궤적, 설치 후 실측 궤적 | 이 글의 검증 설계. L1 7장은 「UE 물리 실제표류(B)」를 비교축으로 두었으나 예측과 같은 계산을 재생하면 자기 비교가 되므로 바꿔 씀 |
| 그림 | 부표 화면, 라벨 | I1 (수치는 가상값으로 캡션 표기) |

## 확인하지 못해 뺀 주장

- 「Epic 공식 문서가 Water 를 완전한 유체역학 시뮬레이션이 아니라고 명시」 : 조사보고서 3.1 의 서술. S4·S5·S6 에서 해당 문장을 찾지 못함
- 「Buoyancy 는 수직 부력만, 수평 표류는 담당 안 함」 : S6 에 River 수역 측면·하류 힘이 있어 그대로 쓸 수 없음. 본문은 「관측 해류를 입력받는 항목 없음」으로 바꿔 씀
- 대한해협 연구 leeway RMSE 9.75km vs 11.71km, 정합도 약 447%↑ / JOET 162% : 원문 미열람
- KIOST 해양스마트시티 디지털트윈, MDPI 2025 하천 디지털트윈 실측 검증 : 원문 미열람
- RealityScan 정밀도·비용(Geo-Marine Letters, THE FUTURE 3D), Fluid Flux 사양 : 원문 미열람
- NCLS 값(0.49 / 0.71) : Table 8 에서 값 확인 안 함. 정의만 사용
- leeway 기울기 단위(풍속 대비 %) : S3 에 단위 표기 없어 「기울기」로만 씀
- 국내 구글 3D 타일 미지원 : 내부 NOTES 판단뿐, 1차 자료 미확인
- OpenDrift 계산 시간 2.1초 : 내부 가정값, 본문 미사용
- 「바람·해류 불확실성 값은 IAMSAR 기준값 준용」 표현 : 독립 검토 지적으로 본문에서 삭제(S3 3.4.2 에 IAMSAR 기준 인용이 있으나 본문 간결화)
- 「SAR 에서 표류 예측에 필요한 입력은 세 가지」 일반화 : S2 의 Leeway 입력 설명으로 한정해 다시 씀
- 표의 CER 값을 Table 8 값과 같은 열에 둔 배치 : Table 10 값으로 분리, 계산식 미확인 명시
- 설치 전 검증에서 「엔진 안에서 재생한 표류」와 비교 : 자기 비교라 삭제, 가상 진실값 궤적으로 교체
