# nw-03 근거 메모 (LPWAN 비교: LoRaWAN, NB-IoT, LTE-M)

확인일 2026-12-07 (자료 열람), 2026-12-15 (초안 작성). 원문은 PDF, doc 을 내려받아 텍스트로 뽑아 검색했다.
3GPP TR 두 건은 .doc 에서 문자열만 추출해 표 셀 값이 대부분 빠졌다. 표 안 숫자는 본문 서술에 나온 것만 썼다.

## 1. 직접 연 1차 자료 (12건)

| 번호 | 자료 | 판, 날짜 | URL |
|---|---|---|---|
| S1 | LoRa Alliance, LoRaWAN 1.0.3 Specification | 2018 | https://lora-alliance.org/wp-content/uploads/2020/11/lorawan1.0.3.pdf |
| S2 | LoRa Alliance, RP002-1.0.3 Regional Parameters | 2021 | https://lora-alliance.org/wp-content/uploads/2021/05/RP002-1.0.3-FINAL-1.pdf |
| S3 | LoRa Alliance, About LoRaWAN (웹 페이지) | 열람 2026-12-07 | https://lora-alliance.org/about-lorawan/ |
| S4 | 3GPP, Standardization of NB-IOT completed (공지) | 2016-06 | https://www.3gpp.org/news-events/3gpp-news/nb-iot-complete |
| S5 | 3GPP TR 45.820 | V13.1.0 (2015-11) | https://www.3gpp.org/ftp/Specs/archive/45_series/45.820/45820-d10.zip |
| S6 | 3GPP TR 36.888 | V12.0.0 (2013-06) | https://www.3gpp.org/ftp/Specs/archive/36_series/36.888/36888-c00.zip |
| S7 | GSMA, Mobile IoT Deployment Guide | 표지 February 2026 | https://www.gsma.com/solutions-and-impact/technologies/internet-of-things/wp-content/uploads/2026/05/Mobile-IoT-Deployment-Guide-digital-new.pdf |
| S8 | GSMA CLP.28 NB-IoT Deployment Guide | v1.0, 2017-08-02 | https://www.gsma.com/newsroom/wp-content/uploads/CLP.28-v1.0.pdf |
| S9 | GSMA CLP.29 LTE-M Deployment Guide | v2.0 | https://www.gsma.com/newsroom/wp-content/uploads//CLP.29-v2.0.pdf |
| S10 | Semtech SX1276/77/78/79 Datasheet | Rev. 4, 2015-03 (유통사 보관본) | https://cdn-shop.adafruit.com/product-files/3179/sx1276_77_78_79.pdf |
| S11 | Wang 외, A Primer on 3GPP Narrowband Internet of Things | arXiv:1606.04171 | https://arxiv.org/abs/1606.04171 |
| S12 | Raza 외, Low Power Wide Area Networks: An Overview | arXiv:1606.07360 | https://arxiv.org/abs/1606.07360 |

## 2. 본문 주장별 출처

| 절 | 주장 | 출처, 위치 |
|---|---|---|
| 1 | LoRa 는 Semtech 가 개발한 변조 | S1 2장 첫 문장 (developed by Semtech) |
| 1 | 게이트웨이가 단말과 네트워크 서버 사이를 중계 | S1 1장 (star-of-stars, gateways relay messages) |
| 1 | LoRaWAN 은 비면허 대역에서 동작 | S3 (operates in unlicensed radio frequency bands) |
| 1 | KR920-923 중심 주파수 920.9~923.3 MHz, 125 kHz, 13채널, EIRP 10/14/23 dBm | S2 2.11.2절 Table 79 (행 13개를 세었다) |
| 1 | KR920-923 은 LBT 만 사용 | S2 2.11.2절 (exclusively uses LBT channel access rule) |
| 1 | NB-IoT 표준화 완료, Release 13, 2016-06 | S4 |
| 1 | LTE-M 정의, Cat-M1/NB1 은 Release 13, Cat-M2/NB2 는 Release 14 | S7 Definitions (MIoT, LTE-M 항목) |
| 1 | 면허 대역을 쓰는 3GPP 표준 LPWA | S7 Definitions (MIoT 항목, using the licenced band) |
| 1 | 대역은 TS 36.101 이 정의, 아시아태평양 1, 3, 5, 8, 18, 20, 26, 28 | S7 4.1절, Table 1 |
| 2 | DR0(SF12, 125 kHz) 250 bit/s | S2 2.11.3절 Table 82 |
| 2 | NB-IoT 최고값은 680비트를 3 ms, 1000비트를 4 ms 에 보낸 계산, 시간 간격을 넣으면 처리량이 더 낮음 | S11 VIII-A절 |
| 2 | TR 45.820 은 NB-IoT 표준 이전의 CIoT 연구 보고서, 후보 방식 NB M2M, NB-CIoT | S5 표제, 7.1절, 7.3절 |
| 2 | Cat-NB2 전송 블록 2,536비트는 양방향 | S7 4.6.1절 (2536 bits on both links) |
| 1 | 지역별 대역 표는 Mobile IoT 전체 기준, 두 기술 구분 없음 | S7 Table 1 (Mobile IoT Regional Frequency usage) |
| 3 | Class A, B, C 설명 | S1 2.1절 |
| 3 | RECEIVE_DELAY1 1초, RECEIVE_DELAY2 2초 (권장 기본값) | S2 2.3절 Default Settings |
| 3 | 비컨 주기 128초 | S1 15장 (beacon period 128 s) |
| 3 | PSM 타이머 T3324, T3412, 최대 약 413일, 186분, 상향은 언제든 가능 | S7 PSM 절 |
| 3 | eDRX 는 PTW 동안만 수신, PSM 보다 절감이 작음 | S7 eDRX 절 |
| 3 | NB-IoT eDRX 20.48~10,485.76초 | S8 Table 1 (eDRX cycle lengths) |
| 3 | LTE-M eDRX 5.12초~43.69분 | S9 6.2절 Recommendations |
| 4 | LTE-M 연결 모드 핸드오버 권고 (주파수 내 Release 13, 주파수 간 Release 14) | S7 4.2.2절 |
| 4 | Release 13 NB-IoT 는 유휴 모드에서만 이동성 측정 | S11 VIII-C절 |
| 4 | 단말이 하나 이상의 게이트웨이와 단일 홉 통신 | S1 1장 |
| 4 | 단말이 추가 신호 절차 없이 다른 기지국으로 이동 | S12 LoRaWAN 절 (hop on to any base station without extra signaling overhead) |
| 4 | VoLTE Release 13 도입, 널리 배치되지 않음, 긴급 호출 의무 시장 제약 | S7 Emerging features 문단, 5.2.6절 |
| 4 | LoRaWAN 은 Private, Public, Community, Satellite 망 | S3 |
| 5 | MCL 계산 틀: (6)=(2)+(3)+(4)+10log((5)), (8)=(6)+(7), (10)=(1)-(8)+(9) | S6 5.2.1.2절 Table 5.2.1.2-1, S5 5.1절 Table 5.1-1 |
| 5 | -174 dBm/Hz | 계산값. 10log10(1.380649e-23 x 290 x 1000) = -173.98. S10 의 RSSI 식에도 -174dBm 표기가 있다 |
| 5 | 감도 -123~-136 dBm (SF7~SF12, 125 kHz), 측정 조건 | S10 2.5.5절 Table 10, RFS_L125_HF |
| 5 | 요구 SNR -7.5~-20 dB | S10 4.1.1.2절 Table 13 |
| 5 | NB-IoT 후보 평가의 단말 송신 전력 23 dBm | S5 7.1.7, 7.3.6절 (NB M2M, NB-CIoT, +23 dBm) |
| 6 | 배터리 수명 계산 절차, 5 Wh, 누설 제외, 보고 간격 2시간·24시간 | S5 5.4절 |
| 6 | 목표 최대 10년 | S5 4.1.4절 |
| 6 | 송신 28 mA (13 dBm), 수신 10.3 mA (Band 1, 125 kHz), 3.3 V, 슬립 0.2 µA | S10 Table 10 (IDDT_L, IDDR_L), 전력 소모 표 (IDDSL) |
| 6 | 전파 점유 시간 식, 심볼 16 ms 초과 시 LowDataRateOptimize | S10 4.1.1.6절, 4.1.1.7절 |
| 6 | LoRaWAN 헤더 13바이트 (MHDR 1 + FHDR 7 + FPort 1 + MIC 4) | S1 4장. S2 Table 87 의 M - N = 8 과 맞는다 |
| 6 | 둘째 수신 창 기본값 921.90 MHz, DR0(SF12, 125 kHz) | S2 2.11.7절 |
| 6 | LoRa 송신 전류 표기는 7 dBm, 13 dBm, 17 dBm(PA_BOOST) 뿐, 14 dBm 없음 | S10 Table 10 |
| 6 | 164 dB 에서 하루 200바이트, 10년 | S11 VIII-D절 |

## 3. 비교 표 셀별 출처

| 행 | LoRaWAN | NB-IoT | LTE-M |
|---|---|---|---|
| 표준 주체 | S1, S2 | S4 | S7 Definitions |
| 주파수 | S3, S2 Table 79 | S7 Definitions. 국내 대역은 못 찾음 | S7 Definitions. 국내 대역은 못 찾음 |
| 채널 대역폭 | S2 Table 79 (125 kHz) | S8 (180 kHz), S11 | S9 부록 표 (1.4 MHz) |
| 최대 데이터 속도 | S2 Table 82 (DR5 5470 bit/s) | S11 VIII-A절 (226.7, 250 kbps) | S8 부록 표 (1 Mbps, HD-FDD 375 kbps, 방향 표기 없음) |
| 최대 결합 손실 | 못 찾음 | S5 (MCL aimed at by the study, 164 dB), S7 4.1.7절 (144 -> 164 dB) | S9 부록 표 (up to 15 dB coverage extension) |
| 최대 응용 페이로드 | S2 Table 87 (N 51, 51, 51, 115, 242, 242) | 못 찾음 | 못 찾음 |
| 최대 전송 블록 | 해당 없음 | S7 4.6.1절 (680, 1000, 2536 비트) | S7 4.2.3절 (1000 -> 2984 비트) |
| 전력 절감 기능 | S1 2.1절 | S7, S8 Table 1 | S7, S9 6.2절 |
| 이동성 | S1 에서 핸드오버 절차 못 찾음, S12 LoRaWAN 절 | S11 VIII-C절 | S7 4.2.2절 |
| 음성 | 못 찾음 | 못 찾음 | S7 5.2.6절 |
| 망 소유 형태 | S3 | 못 찾음 | 못 찾음 |

## 4. 예제 계산 (example.py)

- 난수를 쓰지 않는 결정적 계산이라 seed 가 없다. 실행 명령 `python -X utf8 example.py`, 출력은 본문 코드 블록에 그대로 옮겼다.
- 입력값 출처: 감도, 요구 SNR, 전류, 전압, 점유 시간 식은 S10. EIRP 14 dBm, 922.1 MHz 는 S2. 5 Wh 와 계산 절차는 S5.
- 가정값 (출처 없음, 본문에 가정으로 표시): 게이트웨이 감도 = SX1276 표, 수신 안테나 이득 0 dBi 와 6 dBi, 거리 지수 2.0 과 3.5, 응용 페이로드 20바이트, 프리앰블 설정값 8, 수신 창 심볼 8개, 대기 전류 2 µA 와 20 µA.
- 되짚은 잡음 지수는 감도 표(부호율 4/6)와 SNR 표(부호율 조건 없음)를 함께 쓴 값이다.
- 수신 전류는 처음에 Bands 2&3 값(11.5 mA)을 넣었다가, 920 MHz 대가 Band 1(862~1020 MHz)이어서 10.3 mA 로 고쳐 다시 실행했다.

## 5. 확인 못 해 뺀 주장

- Mekki 외(2019) 비교 논문: ScienceDirect 가 자동 접근을 막아 원문을 열지 못했다. 이 논문의 표 값(사거리, 페이로드 1600바이트, 비용)은 싣지 않았다.
- RP002-1.0.4: 문서 소개 페이지만 열렸고 PDF 를 받지 못했다. KR920-923 값은 1.0.3 기준이다.
- 국내 NB-IoT, LTE-M 사용 대역, 통신사 요금, 커버리지: 공식 자료를 확인하지 못해 싣지 않았다.
- LTE-M 의 MCL 절대값(155.7 dB 등으로 알려진 값): TR 36.888 표 값이 추출되지 않아 싣지 않았다.
- NB-IoT 최대 패킷 크기(1600바이트로 알려진 값), LTE-M 하향 전송 블록 크기: 3GPP TS 36 계열 원문을 열지 않아 「표기 없음」으로 두었다.
- NB-IoT 의 음성 미지원, NB-IoT·LTE-M 자가망 불가: 그렇게 적은 문장을 연 문서에서 찾지 못해 「표기 없음」으로 두었다.
- Semtech 데이터시트의 168 dB 최대 링크 버짓: +20 dBm, 최소 대역폭 조건의 칩 수치여서 LoRaWAN KR920-923 조건과 달라 싣지 않았다.
- TR 45.820 의 NB-IoT 후보별 배터리 수명 표, 3GPP 경로 손실 모델 계수: 표 값이 추출되지 않아 싣지 않았다. 경로 손실은 가정 모델로 대체했다.
- LoRaWAN 프리앰블 8심볼 규정: RP002 에서 문장을 찾지 못해 가정값으로 표시했다.

## 6. 독립 검토 반영 (2026-12-15, 21건)

- 5절: 3GPP 틀에서 송신 전력 자리에 EIRP, 수신 처리 이득 자리에 수신 안테나 이득을 넣었다고 밝히고 결과를 「최대 허용 경로 손실」로 불렀다. example.py 의 MCL 164 dB 뺄셈 출력 줄은 지웠다.
- 6절: 표의 수명을 상한으로 고쳤다. 대기 20 µA 네 경우만 10년 미달로 결론 냈다.
- example.py 에 [5] 를 더했다. 둘째 수신 창을 SF7 로 바꾼 경우의 보고 1회 에너지 구성, 배율(11.7 과 24.5), 대기 20 µA 상한(6.3~8.6년)이다.
- 되짚은 잡음 지수는 식의 검증이 아니라고 고치고 두 표의 부호율 조건 차이를 본문에 적었다.
- 43.69분 = 2,621.44초 는 43.69 x 60 = 2,621.4 로 CLP.28 허용 주기 표의 2621.44 seconds (~44 min) 행과 같은 값이다.
