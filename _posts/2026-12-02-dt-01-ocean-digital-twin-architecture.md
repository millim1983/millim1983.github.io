---
layout: post
title: "해양 디지털트윈 구성 (센서 부표, 게임엔진 시각화, 표류 예측 엔진)"
subtitle: "Unreal Engine 5는 화면을, OpenDrift는 표류 물리를, 공간정보는 지형을, Remote Control API와 MQTT는 데이터 주입을 맡는 역할 분리 구조"
categories: [ax]
tags: [digital-twin, ocean-digital-twin, unreal-engine, opendrift, leeway, search-and-rescue, cesium-for-unreal, remote-control-api, mqtt, iso-23247]
toc: true
mermaid: false
status: published
date: 2026-12-02 01:46:37 +09:00
---

## 1. 다루는 시스템

이 글은 해양 디지털트윈의 구성을 정리한 스터디 노트다. 대상 시스템은 연안 해역에 센서 부표를 여러 대 설치하고, 부표가 익수자를 탐지하면 사고 위치와 시간별 표류 위치를 예측해 관제와 드론에 넘긴다. 구성은 공개 논문과 공식 문서로 확인했다.

부표 한 대는 카메라, 수온, 파고, 유속, GPS 센서를 싣는다. 디지털트윈은 부표들의 값과 바다 상태를 3D 화면에 재현하고, 익수자가 발생하면 지금 위치와 30분 뒤 위치를 계산해 보여 준다. 설치 전 단계에서는 실제 부표 대신 시뮬레이터가 센서값을 만들고, 유속, 파고, 발생 위치를 바꿔 가며 예측을 반복 시험한다.

이 글에서는 시스템을 네 부분으로 나눠 설명한다.

| 부분 | 맡는 일 | 쓰는 도구 |
|---|---|---|
| 시각화 | 해안, 바다, 부표, 표류물, 드론을 3D로 렌더링 | Unreal Engine 5 (Water 플러그인) |
| 표류 예측 엔진 | 해류와 바람으로 표류 궤적 계산, 발견 위치에서 사고 위치 역추정 | OpenDrift (Python), Leeway 모델 |
| 지형 | 실제 위경도에 맞춘 해안 지형과 영상 | 항공 정사영상, DEM, Cesium for Unreal |
| 데이터 주입 | 부표 센서값과 표류 계산 결과를 Unreal Engine에 전달 | Remote Control API (HTTP, WebSocket), MQTT |

이 글에서 「엔진」은 Unreal Engine을 가리키고, 표류 예측 엔진은 OpenDrift로 부른다. 이 구성은 표류 계산을 게임엔진 밖에서 한다. 2절이 그 이유이고, 3절부터 6절이 각 부분의 내부 구조다.

## 2. 게임엔진 물리로 표류를 계산하지 않는 이유

Unreal Engine의 Water 플러그인은 바다, 호수, 강을 스플라인 기반으로 만들고 Landscape 지형과 맞물리게 한다. 파도는 Water Waves 에셋이 만든다. Epic 공식 문서는 엔진이 기본으로 제공하는 파도 시뮬레이션 모델이 Gerstner 모델 하나뿐이라고 밝힌다. Gerstner 파는 파장, 진폭, 방향을 정한 여러 개의 주기 함수를 겹쳐 수면 높이를 시간의 함수로 계산한다. 관측 해류장이나 풍속장을 읽어 들이는 입력은 문서에 없다.

물체가 물에 뜨는 동작은 Buoyancy Component가 맡는다. 공식 문서 설명으로는 물체를 구(pontoon) 몇 개로 단순화한 저비용 부피 근사다. River 수역에서는 하류 방향으로 미는 힘과 기슭에서 밀어내는 힘을 줄 수 있지만, 이 힘의 크기는 수역 설정값으로 정한다. 관측 해류나 풍속을 입력받는 항목은 없다.

OpenDrift 공식 API 문서에 따르면 Leeway 모델이 표류 계산에 쓰는 입력은 세 가지다.

- 주변 해류
- 바람 벡터
- 물체별 표류 특성 (구명조끼 착용 여부, 물체 종류별 계수)

Water 플러그인은 세 가지 중 어느 것도 입력으로 받지 않는다. 그래서 이 구성에서는 Unreal Engine의 바다를 화면용으로만 쓰고, OpenDrift가 계산한 좌표를 받아 그 자리에 표류물을 그린다. 화면의 파도 모양과 표류물의 이동은 서로 다른 계산에서 나온다.

표류 계산을 엔진 밖 Python 프로세스에 두면 엔진 버전을 바꿔도 예측 결과는 그대로이고, 같은 계산을 화면 없이 배치로 수백 번 돌릴 수 있다.

## 3. 표류 예측 엔진 (OpenDrift Leeway)

### 3.1 OpenDrift 프레임워크

OpenDrift는 노르웨이 기상청이 개발한 Python 오픈소스 궤적 모델링 프레임워크다. 2018년 GMD 논문(Dagestad 외)에 따르면 이 기관이 유류 유출, 수색구조, 표류 선박 대응에 매일 운영한다. 같은 논문은 노트북에서 수백만 개 입자 시뮬레이션이 가능하다고 적는다.

구조는 두 갈래다. 해류, 바람, 파랑 같은 강제장(forcing)을 읽는 reader(강제장 입력 모듈)와 입자를 움직이는 모델이다. 논문은 강제장을 해양, 대기, 파랑 모델 출력과 관측값, 사전 지정값에서 받을 수 있다고 설명한다. 부표가 측정한 유속도 강제장으로 넣을 수 있다. 설치 전에는 시뮬레이터가 만든 유속을, 설치 후에는 실측 유속을 같은 reader로 넣는다.

### 3.2 Leeway 모델

익수자 표류에는 OpenDrift의 Leeway 모듈을 쓴다. 공식 API 문서는 Leeway를 미국 해안경비대(USCG)가 개발한 SAR 모델로 소개하고, 물체를 "주변 해류로 이동시키고, 물체별 표류 특성에 따라 바람 벡터의 함수로 이동시킨다"고 설명한다. 물체별 계수는 OBJECTPROP.DAT 표에 들어 있고, `list_object_categories` 로 범주를 조회한다.

물체가 바람에 밀리는 속도(leeway)는 바람 방향 성분(DWL, downwind leeway)과 그 직각 성분(CWL, crosswind leeway)으로 나눈다. 아래 표는 한국 남해에서 마네킹 표류 실험으로 계수를 다시 구한 2026년 Frontiers in Marine Science 논문(Kim 외)의 Table 5 값이다. 기울기는 풍속에 대한 회귀 기울기, Sy/x는 회귀 잔차 표준편차(cm/s)다. 논문은 세 유형 모두 y절편을 0으로 고정했다.

| 대상 | DWL 기울기 | DWL Sy/x (cm/s) | CWL 기울기 (±) | CWL Sy/x (cm/s) |
|---|---|---|---|---|
| 구명조끼 착용 | 0.77 | 1.38 | 0.31 | 0.64 |
| 구명조끼 미착용 | 1.51 | 1.99 | 0.26 | 1.14 |
| 잠수복 착용 | 1.22 | 3.13 | 0.49 | 2.05 |

같은 바람에서 구명조끼 미착용 익수자의 DWL 기울기는 착용자의 약 2배다. 대상 유형을 잘못 고르면 예측 위치가 체계적으로 어긋난다. 그래서 부표 카메라의 탐지 모델이 넘기는 결과에 구명조끼 착용 여부 같은 속성까지 들어가야 OpenDrift가 계수를 고를 수 있다.

### 3.3 정방향 예측과 역추적

정방향 예측은 탐지 위치 주변에 입자를 뿌리고 시간을 앞으로 적분한다. 역추적은 발견 위치에서 사고 발생 위치를 거꾸로 계산한다. GMD 논문은 이 기능을 "전체 변위 벡터의 부호를 바꾸고 음의 시간 스텝으로 적분하는 기본 역추적 기능"이라고 적는다. 관제 화면에는 두 결과를 함께 보낸다. 역추적으로 얻은 추정 사고 위치와, 정방향으로 얻은 시간별 검색 영역이다.

연안 구조 상황에서는 대해역 SAR와 시간 척도가 다르다. 위 Frontiers 논문은 시간 스텝 600초, 예측 12시간으로 평가했다. 드론이 수 분 안에 도착하는 연안 구조라면 스텝 10~60초, 예측 구간 10분~2시간을 착수용 예시값으로 둘 수 있다. 이 값은 논문이 검증한 범위 밖이므로 현장 드리프터 실험으로 다시 맞춰야 한다.

## 4. 통계적 배경 (몬테카를로 앙상블과 예측 검증 지표)

표류 예측의 출력은 입자 수천~수만 개의 분포다. Frontiers 논문은 OpenDrift를 "몬테카를로 기반 확률적 다중 입자 시뮬레이션"으로 설명하고, 사용자가 정한 불확실성 파라미터에 따라 가우시안 섭동을 더한다고 적는다. 이 논문의 설정값은 아래 두 가지다.

- 초기 위치: 위치 오차 0.5해리의 가우시안 분포로 뿌린 입자 10,000개
- 바람 불확실성 0.5노트, 해류 불확실성 0.2노트

입자마다 초기 위치, 바람, 해류, leeway 계수가 조금씩 다르게 뽑힌다. Sy/x는 입자별 leeway를 흩뜨리는 데 쓴다. 회귀식(DWL = 기울기 × 풍속)에서 벗어난 잔차가 정규분포를 따른다고 보고, 입자마다 이 표준편차만큼 leeway를 다르게 뽑는다. 결과 분포의 평균 위치가 예측 위치가 된다. 바깥 입자를 잇는 볼록 껍질(convex hull) 다각형이 검색 영역이다. 화면에서 원으로 그릴 때는 같은 면적의 원 반경(등가 반경)을 쓴다.

검증 지표의 정의는 Frontiers 논문을 따랐다. 값은 12시간 시점, 241건 전체 평균이다. 241건은 논문 Table 8이 집계한 표류 관측 사례 수다.

| 지표 | 정의 | 논문 값 | 출처 |
|---|---|---|---|
| RMSE | 시간 스텝별 관측 위치와 예측 입자 평균 위치 사이 거리의 제곱평균제곱근 | 3.33km | Table 8 |
| LPC | 관측 위치가 검색 영역 안에 들어간 시간 스텝의 비율 | 78.5% | Table 8 |

궤적 모양이 얼마나 비슷한지는 따로 본다. 누적 분리거리를 관측 궤적 누적 길이로 정규화한 Liu-Weisberg 기술 점수(NCLS, 0~1)다.

비교 대상은 IAMSAR 매뉴얼 방식으로 잡은 검색 영역이다. 논문은 이 영역을 50% 확률 반경의 원으로 그렸다. Table 10에 따르면 LPC는 IAMSAR 방식이 99.5%로 높다. 대신 평균 검색 면적은 OpenDrift 85.2km², IAMSAR 방식 536.3km²다. 영역을 넓게 잡으면 포함률은 올라가지만 수색 자원이 그만큼 더 든다. 논문은 이 맞교환을 CER(검색 면적 1km²당 확보한 LPC, %/km²)로 나타내고, Table 10에 OpenDrift 0.982, IAMSAR 방식 0.186을 적는다. 이 값은 평균 LPC를 평균 면적으로 나눈 값(78.5 / 85.2, 약 0.92)과 같지 않다. 논문의 계산식(식 32)은 확인하지 못해 논문 값을 그대로 옮긴다.

입자 수를 정할 때는 수렴을 확인한다. 예를 들어 입자 수를 2,000, 5,000, 10,000으로 늘려 가며 평균 위치와 검색 면적이 더 이상 크게 바뀌지 않는 지점을 찾는다. 몬테카를로 추정의 표준오차는 입자 수의 제곱근에 반비례하므로, 입자를 4배로 늘려야 평균 위치 추정 오차가 절반이 된다.

## 5. 데이터 주입 (Remote Control API, MQTT)

엔진 바깥에서 계산한 값을 엔진 안 액터에 넣는 경로는 두 개다.

Remote Control API는 Unreal Engine 안에서 도는 웹서버가 HTTP 요청과 WebSocket 메시지를 받는 API다. 공식 문서 기준으로 이 웹서버는 HTTP를 30010번, WebSocket을 30020번 포트로 받는다. 패키지 빌드나 `-game` 실행에서는 기본으로 꺼져 있어 `-RCWebControlEnable` 플래그가 필요하다. `PUT /remote/object/call` 은 메모리에 올라온 객체의 함수를 호출하고, 요청 본문에 `objectPath`, `functionName`, `parameters` 를 담는다. WebSocket으로 보낼 때는 `MessageName` 을 `http` 로 두고 `Url`, `Verb`, `Body` 를 `Parameters` 안에 넣는다. OpenDrift 계산 결과는 이 경로로 들어간다. 엔진 안에 표류 관리 액터를 하나 두고, 목표 좌표, 검색 영역, 경과 시간을 인자로 받는 함수를 노출한다.

MQTT는 부표 센서 스트림에 쓴다. OASIS MQTT 5.0 표준은 MQTT를 클라이언트-서버 발행/구독 메시징 프로토콜로 정의하고, 전달 보장 수준을 최대 1회, 최소 1회, 정확히 1회 세 단계로 둔다. 이 구성에서는 부표 번호와 센서 종류로 토픽을 나눈다(예: `buoy/07/current`, `buoy/07/wave`, `buoy/07/event`). 시뮬레이터가 발행하던 토픽에 실측 부표가 같은 형식으로 발행하면 Unreal Engine과 OpenDrift는 코드 변경 없이 실측값을 받는다.

계산 주기와 화면 주기는 다르다. OpenDrift는 사고 발생 시점에 한 번, 이후 수십 초마다 다시 계산해 결과를 보낸다. 엔진은 받은 좌표 사이를 보간해 매 프레임 그린다. 예를 들어 유속을 0.42m/s로 가정하면 표류물은 1분에 약 25m 움직인다. 계산 결과가 화면에 수 초 늦게 반영되면 위치 차이는 수 미터 수준이다.

![부표 여러 대와 센서값 목록을 띄운 Unreal Engine 시뮬레이션 화면](/assets/img/dt-01/buoy-select-viewport.png)
*그림. 이 구성으로 만든 Unreal Engine 5 시뮬레이션 화면. 왼쪽 목록은 부표별 수온, 파고, 유속이고 오른쪽은 선택한 부표의 상세값이다. 화면의 수치는 시뮬레이터가 만든 가상값이다.*

![부표 위에 센서값 라벨을 표시한 화면](/assets/img/dt-01/buoy-labels.png)
*그림. 부표마다 수온(T), 유의파고(Hs), 유속(V)과 상태 색(정상, 주의, 경보)을 띄운 라벨. 수치는 시뮬레이션 가상값이다.*

## 6. 지형 (정사영상, DEM, Cesium for Unreal)

Unreal Engine의 월드 좌표는 센티미터 단위 평면 직교좌표다. 부표 위치와 표류 예측 결과는 위경도로 나온다. 두 좌표를 맞추는 일은 Cesium for Unreal의 CesiumGeoreference 액터가 한다. 내부적으로 지구 중심 고정(ECEF) 좌표계와 WGS84 타원체를 쓰고, 원점 위도, 경도, 높이를 정하면 그 지점이 레벨의 (0, 0, 0)이 된다. `TransformLongitudeLatitudeHeightPositionToUnreal` 함수가 경도, 위도(도)와 타원체고(m)를 엔진 좌표로 바꾼다.

원점은 대상 해역의 중심 근처에 둔다. 원점에서 멀어질수록 부동소수점 정밀도가 떨어져 정점이 흔들리기 때문이다(공식 레퍼런스의 OriginPlacement 설명).

이 시뮬레이션의 지형 입력은 국내 공공 항공 정사영상(지상 해상도 0.25m)과 공개 DEM이다. 국내 정사영상은 TM 투영 좌표계(EPSG:5186)로 배포되므로 WGS84 위경도로 변환한 뒤 Cesium 좌표계에 올린다. 광역 3D 타일은 네트워크로 스트리밍하는 방식이라 오프라인 배포본에 넣기 어렵다고 판단했고(1차 자료로 확인한 제약은 아니다), 보유한 DEM과 정사영상을 엔진 지형으로 굽는 방식을 택했다. 부표 주변처럼 더 정밀한 구역은 드론 사진측량으로 메시를 만들어 덧붙일 수 있다.

## 7. ISO 23247 디지털트윈 계층과의 대응

ISO 23247은 제조 분야 디지털트윈 프레임워크 표준이고, 2021년에 나온 Part 2가 참조 아키텍처를 정한다. Part 2는 영역(domain)을 네 개로 나눈다. 관측 대상 제조 영역, 장치 통신 영역, 디지털트윈 영역, 사용자 영역이다. 관측 대상 영역은 프레임워크 바깥에 있고, 구현은 나머지 세 영역으로 나눠야 한다(5.2.1절). 디지털트윈 영역의 정의에는 시각화, 동기화, 이력 보관, 데이터 분석, 시뮬레이션, 최적화가 들어 있다(3.4절).

표준 제목은 제조용이지만 서문은 다른 분야도 다른 데이터 표준으로 같은 틀을 쓸 수 있다고 적는다. 아래 표는 이 글에서 해양 구성을 네 영역에 대응시켜 본 결과다.

| ISO 23247-2 영역 | 해양 디지털트윈 구성 요소 |
|---|---|
| 관측 대상 영역 | 연안 해역, 부표, 익수자, 드론 |
| 장치 통신 영역 | 부표 센서 수집, MQTT 브로커, 드론 제어 신호 |
| 디지털트윈 영역 | OpenDrift(시뮬레이션), Unreal Engine 화면(시각화), 검증 지표 기록(분석, 이력 보관) |
| 사용자 영역 | 관제 요원, 출동 판단 화면, 외부 관제 시스템 |

이렇게 놓으면 2절의 결정이 표준 계층 안에서도 설명된다. 시뮬레이션과 시각화는 같은 디지털트윈 영역에 속하지만 표준은 둘을 별개 기능으로 나열한다. 두 기능을 다른 프로그램이 맡아도 표준 구조와 어긋나지 않는다. 장치 통신 영역을 MQTT 토픽 규약으로 분리해 두면, 시뮬레이터에서 실측 부표로 바뀌는 일이 장치 통신 영역 안에서 끝난다.

## 8. 익수자 1건의 처리 순서 (가정 예시)

예를 들어 다음 조건을 가정해 보자. 부표 하나의 카메라가 구명조끼를 입지 않은 익수자를 탐지했고, 부표군이 측정한 유속은 0.42m/s(방위 210도), 풍속은 6m/s다.

1. 부표가 `buoy/07/event` 토픽에 탐지 위치와 신뢰도를 발행한다.
2. OpenDrift가 이벤트를 받아 구명조끼 미착용 범주로 입자 5,000개를 뿌리고 30분을 정방향 계산한다. 같은 강제장으로 역추적을 돌려 추정 사고 위치를 구한다.
3. 결과(5분, 15분, 30분 시점의 평균 위치와 검색 영역, 추정 사고 위치)를 JSON으로 만들어 Remote Control API로 엔진의 표류 관리 액터에 보낸다.
4. 엔진은 표류물과 검색 영역을 그리고, 드론 목표점을 예측 위치로 갱신한다.
5. 드론 스테이션에서 목표까지 1.4km, 순항속도 18m/s라면 도착까지 약 78초다. 그동안 표류물은 0.42m/s로 약 33m 움직인다. 목표점은 도착 예정 시점의 예측 위치로 계속 바뀐다.
6. 설치 전 시험에서는 정답 궤적을 예측과 따로 만든다. 예를 들어 시뮬레이터가 강제장에 예측 때와 다른 잡음을 넣어 만든 가상 표류 궤적을 진실값으로 두고, OpenDrift 예측과의 RMSE와 LPC를 기록한다. 이 비교는 모델 자체의 구조 오차를 드러내지 못하므로, 설치 후에는 실측 궤적을 진실값으로 바꿔 같은 지표를 다시 기록한다.

이 한 건을 유속, 파고, 발생 위치, 대상 유형 조합으로 바꿔 가며 돌리면 수백 건의 시험 결과가 같은 지표로 쌓인다.

## 9. AI가 한 일과 사람이 해야 하는 일

이 글의 자료 조사와 문헌 대조는 AI 에이전트와 함께 했다. 에이전트는 공식 문서와 논문에서 문장과 표를 찾아 대조했다. 2차 자료의 서술 중 「Epic 문서가 Water 플러그인을 완전한 유체역학 시뮬레이션에서 제외한다고 명시했다」는 공식 문서에서 같은 문장을 찾지 못해 뺐다. 이런 판정은 원문을 연 뒤 사람이 내린다.

설치 해역의 leeway 계수 보정, 연안 시간 척도에 맞춘 스텝과 예측 구간 결정, 예측 오차를 어디까지 허용할지는 현장 실험 자료와 운영 기관의 판단이 필요한 일이다.

## 참고 자료

- Dagestad, K.-F. 외 (2018). OpenDrift v1.0: a generic framework for trajectory modelling. Geoscientific Model Development 11, 1405-1420. https://gmd.copernicus.org/articles/11/1405/2018/
- OpenDrift Leeway 모델 API 문서. https://opendrift.github.io/autoapi/opendrift/models/leeway/index.html
- Kim, J.-C. 외 (2026). Application of OpenDrift-based trajectory prediction for maritime search and rescue: a case study in the South Sea of Korea. Frontiers in Marine Science. https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2026.1852504/full
- Epic Games. Water System in Unreal Engine. https://dev.epicgames.com/documentation/en-us/unreal-engine/water-system-in-unreal-engine
- Epic Games. Simulating Waves Using the Water Waves Asset. https://dev.epicgames.com/documentation/unreal-engine/simulating-waves-using-the-water-waves-asset-in-unreal-engine
- Epic Games. Water Buoyancy Component. https://dev.epicgames.com/documentation/unreal-engine/water-buoyancy-component-in-unreal-engine
- Epic Games. Remote Control for Unreal Engine. https://dev.epicgames.com/documentation/en-us/unreal-engine/remote-control-for-unreal-engine
- Epic Games. Remote Control Quick Start. https://dev.epicgames.com/documentation/en-us/unreal-engine/remote-control-quick-start-for-unreal-engine
- Epic Games. Remote Control API HTTP Reference. https://dev.epicgames.com/documentation/en-us/unreal-engine/remote-control-api-http-reference-for-unreal-engine
- Epic Games. Remote Control API WebSocket Reference. https://dev.epicgames.com/documentation/en-us/unreal-engine/remote-control-api-websocket-reference-for-unreal-engine
- Cesium. Cesium for Unreal Quickstart. https://cesium.com/learn/unreal/unreal-quickstart/
- Cesium. ACesiumGeoreference Class Reference. https://cesium.com/learn/cesium-unreal/ref-doc/classACesiumGeoreference.html
- ISO 23247-2:2021 Automation systems and integration, Digital twin framework for manufacturing, Part 2: Reference architecture (공개 미리보기). https://cdn.standards.iteh.ai/samples/78743/024341895c784ad18c5f6361d5ae074e/ISO-23247-2-2021.pdf
- OASIS. MQTT Version 5.0. https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html
