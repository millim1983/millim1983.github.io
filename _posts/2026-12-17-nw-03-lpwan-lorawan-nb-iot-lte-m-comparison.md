---
layout: post
title: "LPWAN 비교 (LoRaWAN, NB-IoT, LTE-M, 링크 버짓, 배터리 수명)"
subtitle: "표준 주체, 주파수, 대역폭, 데이터 속도, 최대 결합 손실, 전력 절감 기능을 명세와 3GPP 문서로 맞대어 보고, 수신 감도와 배터리 수명을 가정값으로 계산한다"
categories: [design-architecture]
tags: [lpwan, lorawan, nb-iot, lte-m, link-budget, receiver-sensitivity, psm, edrx, battery-life, iot-network]
toc: true
mermaid: false
math: true
status: published
date: 2026-12-17 15:43:46 +09:00
---

## 0. 이 글의 범위

[해양 디지털트윈 구성](/ax/dt-01-ocean-digital-twin-architecture/)에서는 센서 부표의 값을 MQTT로 받는 구조를 다뤘다. 이 글은 그런 원격 센서 단말이 쓸 수 있는 저전력 광역 통신(LPWAN, Low Power Wide Area Network) 세 가지를 비교한다. 대상은 LoRaWAN, NB-IoT, LTE-M이다.

이 글은 LoRa Alliance 명세, 3GPP 기술 보고서, GSMA 배포 가이드와 CLP 문서 2건, Semtech 데이터시트, 논문 2편을 읽고 정리한 조사 노트다. 직접 측정한 값은 없다. 값에는 출처와 조건을 붙였고, 문서에서 찾지 못한 값은 「표기 없음」으로 두었다. 통신사 요금과 커버리지는 다루지 않는다. 5절과 6절의 계산은 가정값을 넣은 어림이다.

## 1. 표준 주체와 주파수

LoRaWAN 명세는 LoRa Alliance가 낸다. LoRaWAN 1.0.3 명세는 LoRa를 Semtech가 개발한 무선 변조로 소개한다. 망은 게이트웨이가 단말과 네트워크 서버 사이를 중계하는 구조다. LoRa Alliance 소개 페이지는 LoRaWAN이 비면허 대역에서 동작한다고 적는다.

지역별 채널은 Regional Parameters 문서가 정한다. RP002-1.0.3의 국내 항목은 KR920-923이다. 중심 주파수 920.9~923.3 MHz에 125 kHz 채널 13개가 있다. 단말 최대 EIRP(등가 등방 복사 전력)는 920.9~921.9 MHz에서 10 dBm, 922.1~923.3 MHz에서 14 dBm이고 게이트웨이는 23 dBm이다. 같은 문서는 KR920-923이 채널 접근에 LBT(Listen Before Talk, 송신 전 채널 감지)만 쓴다고 적는다.

NB-IoT와 LTE-M은 3GPP 표준이다. 3GPP는 2016년 6월 공지에서 NB-IoT 표준화를 Release 13으로 마쳤다고 알렸다. GSMA Mobile IoT Deployment Guide(2026년 2월 표기, 이하 GSMA 배포 가이드)는 LTE-M을 Release 13에서 나온 LTE-MTC 기술의 업계 약칭으로 정의한다. 단말 등급은 Release 13의 Cat-M1과 Cat-NB1, Release 14의 Cat-M2와 Cat-NB2다.

GSMA 배포 가이드는 두 기술을 면허 대역을 쓰는 3GPP 표준 LPWA 기술로 묶고, 쓸 수 있는 대역은 3GPP TS 36.101이 정한다고 적는다. 같은 가이드의 지역별 조사 표에서 아시아태평양은 대역 1, 3, 5, 8, 18, 20, 26, 28이다. 이 표는 두 기술을 나누지 않은 지역 단위 값이어서 국내에서 쓰는 대역은 이번 조사에서 확인하지 못했다.

## 2. 같은 항목으로 본 비교

| 항목 | LoRaWAN | NB-IoT | LTE-M |
|---|---|---|---|
| 표준 주체 | LoRa Alliance | 3GPP (Release 13 도입) | 3GPP (Release 13 도입) |
| 주파수 | 비면허. 국내 KR920-923 (920.9~923.3 MHz) | 면허 대역. 국내 대역 표기 없음 | 면허 대역. 국내 대역 표기 없음 |
| 채널 대역폭 | 125 kHz (KR920-923) | 180 kHz | 1.4 MHz (Cat-M1) |
| 최대 데이터 속도 | 5,470 bit/s (DR5, SF7, 125 kHz) | 하향 226.7 kbps, 상향 250 kbps (Release 13 Cat-NB1, 계층 1 최고값) | 1 Mbps, 반이중 FDD는 375 kbps (Release 13 Cat-M1, 방향 표기 없음) |
| 최대 결합 손실 | 표기 없음 | 164 dB (TR 45.820 연구 목표값) | 절대값 표기 없음. 최대 15 dB 커버리지 확장 |
| 최대 응용 페이로드 | 51~242바이트 (DR0~DR5, 리피터 비호환, MAC 옵션 필드 FOpts 없음) | 표기 없음 | 표기 없음 |
| 최대 전송 블록 | 해당 없음 | Release 13(Cat-NB1) 하향 680비트, 상향 1,000비트. Release 14(Cat-NB2) 양방향 2,536비트 | Release 13 상향 1,000비트, Release 14 상향 2,984비트. 하향 표기 없음 |
| 수신 동작, 전력 절감 기능 | Class A, B, C | PSM, eDRX (CLP.28 허용 주기 20.48~10,485.76초) | PSM, eDRX (CLP.29 권고 주기 5.12~2,621.44초) |
| 이동성 | 1.0.3 명세에 핸드오버 절차 표기 없음. Raza 등은 추가 신호 없이 다른 게이트웨이로 이동한다고 적음 | Release 13은 유휴 모드 측정만 | 연결 모드 핸드오버 (주파수 내 Release 13, 주파수 간 Release 14) |
| 음성 | 표기 없음 | 표기 없음 | VoLTE (Release 13 도입) |
| 망 소유 형태 | Private, Public, Community, Satellite | 표기 없음 | 표기 없음 |

*확인일 2026-12. LoRaWAN 열은 RP002-1.0.3(KR920-923), LoRaWAN 1.0.3 명세(Class, 이동성), Raza 등(2016)(이동성), LoRa Alliance 소개 페이지다. NB-IoT 열의 표준 주체는 3GPP 공지, 대역폭과 eDRX는 GSMA CLP.28, 데이터 속도와 이동성은 Wang 등(2016), 결합 손실은 3GPP TR 45.820, 나머지는 GSMA 배포 가이드다. LTE-M 열의 대역폭과 eDRX, 커버리지 확장은 GSMA CLP.29, 데이터 속도는 GSMA CLP.28 부록 표, 나머지는 GSMA 배포 가이드다.*

표에서 조건을 맞춰 읽어야 하는 줄이 있다.

- 데이터 속도: LoRaWAN 값은 RP002-1.0.3 표의 물리 계층 비트레이트 표시값이다. 가장 느린 DR0(데이터 속도 번호 0, 확산 계수 SF12)은 250 bit/s다. NB-IoT 값은 Wang 등(2016)이 가장 큰 전송 블록을 하향 3 ms, 상향 4 ms에 보낸다고 보고 계산한 최고값이다. 같은 논문은 제어 정보와 응답 사이 시간 간격을 넣으면 실제 처리량이 이보다 낮다고 적는다.
- 최대 결합 손실(MCL, Maximum Coupling Loss): 164 dB는 NB-IoT 표준 이전의 CIoT 연구 보고서인 TR 45.820이 목표로 둔 값이다. GSMA 배포 가이드는 NB-IoT의 커버리지 확장 기능이 MCL을 144 dB에서 최대 164 dB로 올린다고 적는다. LTE-M은 CLP.29가 최대 15 dB 커버리지 확장이라고만 적는다. 기준이 되는 절대값이 그 문서에 없어 dB 값으로 옮기지 않았다.
- 페이로드와 전송 블록: LoRaWAN의 51~242바이트는 응용 계층 값이고 3GPP의 전송 블록은 물리 계층 단위다. 계층이 달라 줄을 나눴다.

## 3. 수신 동작과 전력 절감 기능

이 글은 세 기술의 수신 동작 방식을 수신기를 꺼 두는 시간으로 비교한다. 꺼 둔 동안에는 망이 단말에 하향을 보낼 수 없다. LoRaWAN Class C는 수신 창을 거의 계속 여는 방식이라 절전 기능에 넣지 않고 수신 동작으로 함께 적는다.

LoRaWAN 1.0.3 명세는 단말을 세 가지 Class로 나눈다.

- Class A: 상향 전송 뒤에 짧은 수신 창을 두 번 연다. 명세는 Class A를 전력이 가장 낮은 방식으로 설명한다. 그 밖의 시각에 서버가 보낼 하향은 다음 상향까지 기다린다. RP002-1.0.3의 권장 기본값은 첫 창이 상향 종료 1초 뒤, 둘째 창이 2초 뒤다.
- Class B: 게이트웨이의 비컨에 시각을 맞추고 예약된 시각에 수신 창을 더 연다. 명세의 비컨 주기는 128초다.
- Class C: 송신할 때를 빼고 수신 창을 거의 계속 연다. 명세는 Class C가 Class A, B보다 전력을 더 쓰고 하향 지연은 가장 짧다고 적는다.

NB-IoT와 LTE-M은 PSM과 eDRX를 쓴다. GSMA 배포 가이드는 두 기능을 이렇게 설명한다.

- PSM(Power Saving Mode): 단말이 타이머 두 개를 망에 요청한다. T3324는 유휴 상태에서 페이징을 듣는 시간이다. T3412는 주기적 위치 갱신(TAU) 사이 간격이다. T3324가 끝난 뒤부터 다음 TAU까지 단말은 하향 메시지를 받지 못한다. 최대값은 T3412가 약 413일, T3324가 186분이다. 단말이 먼저 보내는 상향은 PSM 중에도 언제든 가능하다.
- eDRX(Extended Discontinuous Reception): 단말이 일정 주기마다 페이징 창(PTW) 동안만 수신기를 켠다. GSMA 배포 가이드는 eDRX의 전력 절감이 PSM보다 작고, 대신 단말에 닿을 수 있는 간격이 짧다고 적는다.

eDRX 주기는 두 문서의 성격이 다르다. CLP.28의 NB-IoT 허용 주기 표는 20.48초에서 10,485.76초(약 175분)까지다. CLP.29는 LTE-M에 5.12초에서 2,621.44초(43.69분)까지를 권고한다. 허용 범위와 권고 범위라 두 값으로 최대 주기를 비교하지 않는다.

## 4. 이동성, 음성, 망 소유

이동성은 LTE-M 쪽 표기가 가장 많다. GSMA 배포 가이드는 LTE-M의 연결 모드 핸드오버를 권고한다. Wang 등(2016)은 Release 13 NB-IoT 단말이 연결 모드 이동성 측정을 하지 않고 유휴 모드에서만 측정한다고 적는다. LoRaWAN 1.0.3 명세는 단말이 하나 이상의 게이트웨이와 단일 홉으로 통신한다고 적는다. 핸드오버 절차는 이 명세에서 찾지 못했다. Raza 등(2016)은 LoRaWAN 단말이 추가 신호 절차 없이 다른 게이트웨이(원문 base station)로 옮겨 갈 수 있다고 적는다.

음성은 LTE-M에만 표기가 있다. GSMA 배포 가이드는 VoLTE 지원이 Release 13에 들어왔고 세계 시장에서 널리 배치되지는 않았다고 적는다. 같은 가이드는 긴급 호출이 의무인 시장에서는 이 제한적 VoLTE 구현을 쓸 수 없다고 덧붙인다.

망 소유 형태는 LoRaWAN 쪽만 표기가 있다. LoRa Alliance 소개 페이지는 LoRaWAN을 Private, Public, Community, Satellite 망으로 구현할 수 있다고 적는다. NB-IoT와 LTE-M의 자가망 구축 가능 여부는 이번에 연 GSMA, 3GPP 문서에 표기가 없다.

## 5. 링크 버짓과 수신 감도 계산

3GPP TR 36.888(5.2.1.2절)과 TR 45.820(5.1절)은 같은 항목 구성의 표로 MCL을 계산한다. 유효 잡음 전력에 요구 SINR을 더해 수신 감도를 구하고, 송신 전력에서 수신 감도를 뺀 뒤 수신 처리 이득을 더한다. 이 글은 이 틀에서 송신 전력 자리에 EIRP를, 수신 처리 이득 자리에 수신 안테나 이득을 넣었다. 그래서 아래 $$L_{max}$$는 MCL이 아니라 최대 허용 경로 손실이다.

$$S = -174 + 10\log_{10}B + N_F + \gamma$$

$$L_{max} = P_{tx} + G_{rx} - S$$

$$S$$는 수신 감도(dBm), $$B$$는 대역폭(Hz), $$N_F$$는 수신기 잡음 지수(dB)다. $$\gamma$$는 요구 SINR(dB)이고, 간섭 여유를 0으로 두었으므로 이 글에서는 요구 SNR과 같다. -174 dBm/Hz는 온도 290 K에서 볼츠만 상수와 온도를 곱한 열잡음 밀도다. $$P_{tx}$$는 송신 EIRP(dBm), $$G_{rx}$$는 수신 안테나 이득(dBi)이다. 케이블 손실은 0으로 두었다.

감도 값은 Semtech SX1276 데이터시트(Rev. 4, 제조사 발표)의 125 kHz 표에서 가져왔다. 표의 조건은 3.3 V, 25도, 부호율 4/6, 패킷 오류율 1%, 페이로드 64바이트다. 요구 SNR은 같은 데이터시트의 SF별 복조기 SNR 표 값이다. 가정은 세 가지다. 게이트웨이 수신 감도가 이 표와 같다. 단말은 KR920-923 최대 EIRP 14 dBm으로 보낸다. 경로 손실은 로그 거리 모델을 따른다.

$$L(d) = L_0 + 10n\log_{10}d$$

$$d$$는 거리(m), $$n$$은 거리 지수, $$L_0$$는 922.1 MHz의 1 m 자유 공간 손실이다.

```text
[1] 감도식으로 되짚은 잡음 지수 (B = 125 kHz)
    열잡음 바닥 -174 + 10log10(B) = -123.03 dBm
    SF7: 감도 -123 dBm, 요구 SNR -7.5 dB -> NF = 7.53 dB
    SF8: 감도 -126 dBm, 요구 SNR -10.0 dB -> NF = 7.03 dB
    SF9: 감도 -129 dBm, 요구 SNR -12.5 dB -> NF = 6.53 dB
    SF10: 감도 -132 dBm, 요구 SNR -15.0 dB -> NF = 6.03 dB
    SF11: 감도 -133 dBm, 요구 SNR -17.5 dB -> NF = 7.53 dB
    SF12: 감도 -136 dBm, 요구 SNR -20.0 dB -> NF = 7.03 dB

[2] 상향 최대 허용 경로 손실과 거리 (EIRP 14 dBm, 922.1 MHz)
    1 m 자유 공간 손실 L0 = 31.74 dB
    G_rx 0 dBi, SF7: L_max = 137 dB, 거리 n=2.0 -> 183.2 km, n=3.5 -> 1.02 km
    G_rx 0 dBi, SF12: L_max = 150 dB, 거리 n=2.0 -> 818.1 km, n=3.5 -> 2.39 km
    G_rx 6 dBi, SF7: L_max = 143 dB, 거리 n=2.0 -> 365.5 km, n=3.5 -> 1.51 km
    G_rx 6 dBi, SF12: L_max = 156 dB, 거리 n=2.0 -> 1,632.4 km, n=3.5 -> 3.55 km
```

[1]에서 감도와 요구 SNR을 감도식에 넣어 거꾸로 푼 잡음 지수는 SF별로 6.03~7.53 dB다. 잡음 지수는 데이터시트에 없는 값이다. 그래서 이 계산은 식의 검증이 아니고, 두 표 값이 함께 가리키는 잡음 지수의 범위다. 감도 표는 부호율 4/6 조건이고 SNR 표에는 부호율 표기가 없다.

[2]에서 SF12의 최대 허용 경로 손실은 SF7보다 13 dB 크다. 감도 표의 차이(-123 대 -136 dBm)가 그대로 옮겨진 값이다. 수신 안테나 이득을 0에서 6 dBi로 바꾸면 SF12 값은 150 dB에서 156 dB가 된다.

SF12의 150 dB와 TR 45.820의 MCL 목표 164 dB는 같은 양이 아니다. 150 dB는 EIRP 14 dBm, 단말용 칩 감도, 수신 안테나 이득 0 dBi를 넣은 경로 손실이다. 164 dB는 3GPP 틀대로 송신 전력과 수신 처리 이득을 넣는 값이고, TR 45.820의 CIoT 후보 방식 평가(NB M2M, NB-CIoT)는 단말 송신 전력 23 dBm을 가정했다. 두 값의 차이를 커버리지 차이로 읽을 수 없다.

거리는 지수 가정에 좌우된다. 같은 150 dB가 $$n$$ 2.0에서 약 818 km, 3.5에서 약 2.4 km다. 2.0은 장애물이 없는 자유 공간 값이고 3.5는 예로 넣은 값이다. 이 계산에서 거리를 결론으로 삼을 수 없다. 설치 지점의 경로 손실은 측정으로 정한다.

## 6. 배터리 수명 추정

TR 45.820(5.4절)은 배터리 수명을 두 단계로 구한다. 보고 1회의 송신, 수신, 유휴 에너지를 더하고, 하루 보고 횟수를 곱한 뒤 절전 상태의 하루 에너지를 더한다. 배터리는 5 Wh로 두고 누설은 넣지 않는다. 보고 간격은 2시간과 24시간 두 가지다. 이 연구의 목표는 5 Wh로 최대 10년이다.

이 글은 같은 절차를 LoRaWAN Class A 단말에 적용했다. 전류는 SX1276 데이터시트(제조사 발표) 값이다. 14 dBm 송신 전류 표기가 없어 13 dBm의 28 mA를 썼다. 5절의 EIRP 14 dBm 조건보다 송신 에너지를 적게 잡은 셈이다. 125 kHz 수신은 10.3 mA(862~1020 MHz 대역), 전압은 3.3 V다. 전파 점유 시간은 같은 데이터시트의 식으로 구했다. 가정은 네 가지다.

- 응용 페이로드 20바이트에 LoRaWAN 헤더 13바이트를 더한다. 부호율은 4/5, 프리앰블 설정값은 8이다.
- 수신 창 두 개를 각각 심볼 8개 길이만큼 연다. 둘째 창은 RP002-1.0.3의 KR920-923 기본값인 DR0(SF12)이다. 하향 수신은 없다.
- MCU를 포함한 대기 전류는 2 µA와 20 µA 두 경우를 본다. 데이터시트의 칩 슬립 전류는 0.2 µA(전형값)이고, 두 값은 예로 넣은 가정이다.
- MCU 동작 전류, LBT 수신, 배터리 자기방전은 넣지 않았다.

```text
[3] 전파 점유 시간 (응용 20바이트 + 헤더 13바이트, 125 kHz, CR 4/5)
    SF7: 심볼 1.024 ms, 점유 시간 71.9 ms
    SF12: 심볼 32.768 ms, 점유 시간 1810.4 ms

[4] 배터리 수명 상한 (5 Wh, 3.3 V, 자기방전·MCU 동작 전류·LBT 수신 제외, 둘째 수신 창 SF12)
    SF  보고/일  대기uA  보고1회(mJ)  대기(J/일)  평균전류(uA)  상한(년)
     7       1       2       15.84      0.570         2.06     84.1
     7       1      20       15.84      5.702        20.06      8.6
     7      12       2       15.84      0.570         2.67     64.9
     7      12      20       15.84      5.702        20.67      8.4
    12       1       2      185.10      0.570         2.65     65.3
    12       1      20      185.10      5.702        20.65      8.4
    12      12       2      185.10      0.570         9.79     17.7
    12      12      20      185.10      5.702        27.79      6.2

[5] 보고 1회 에너지 구성 (둘째 수신 창 SF12 와 SF7 비교)
    둘째창  상향SF  송신(mJ)  첫창(mJ)  둘째창(mJ)  합계(mJ)
    SF12    SF7         6.65      0.28        8.91     15.84
    SF12    SF12      167.28      8.91        8.91    185.10
    SF7     SF7         6.65      0.28        0.28      7.20
    SF7     SF12      167.28      8.91        0.28    176.47
    둘째 창 SF12: SF12 / SF7 보고 1회 에너지 배율 = 11.7
    둘째 창 SF7: SF12 / SF7 보고 1회 에너지 배율 = 24.5
    둘째 창 SF7, 대기 20 uA 일 때 수명 상한(년): SF7 1회/일 8.6, SF7 12회/일 8.5, SF12 1회/일 8.4, SF12 12회/일 6.3
```

[4]의 값은 자기방전, MCU 동작 전류, LBT 수신을 뺀 계산이다. 뺀 항목은 모두 소모를 늘리므로 표의 값은 수명의 상한이다. 수십 년으로 나온 값은 배터리 수명으로 읽지 않는다. 이 표에서 읽을 수 있는 것은 가정을 바꿨을 때의 변화와, 상한이 10년에 못 미치는 조합이다.

- 보고 1회 에너지는 SF12가 SF7의 약 11.7배다(185.10 대 15.84 mJ). 이 배율은 둘째 수신 창이 SF12일 때의 값이다. 이때 SF7 보고 1회 15.84 mJ 중 8.91 mJ가 둘째 창 몫이다. [5]에서 둘째 창을 SF7로 바꾸면 배율은 약 24.5배가 된다.
- 대기 전류를 2 µA에서 20 µA로 바꾸면 SF7, 하루 1회 조건의 상한은 84.1년에서 8.6년으로 줄어든다. SF12, 하루 12회 조건은 17.7년에서 6.2년으로 줄어든다.
- 대기 20 µA인 네 경우는 상한이 6.2~8.6년이라 뺀 항목을 넣어도 10년에 닿지 않는다. 둘째 창을 SF7로 바꿔도 6.3~8.6년이다.
- 대기 2 µA인 네 경우의 상한은 10년을 넘는다. 뺀 항목을 넣은 뒤의 수명은 이 계산으로 알 수 없다.

NB-IoT의 배터리 수치는 출처가 따로 있다. Wang 등(2016)은 결합 손실 164 dB인 단말이 하루 평균 200바이트를 보낼 때 10년 수명에 닿을 수 있다고 적는다. 이 값과 위 표는 송신 전력, 페이로드, 절전 전력 가정이 달라 나란히 비교하지 않는다.

## 7. 이 글의 정리

2절 표에서 세 기술의 표기가 다른 줄은 아래와 같다.

- 주파수와 망 소유: LoRaWAN은 비면허 대역, NB-IoT와 LTE-M은 면허 대역 기술이다. 이번에 연 문서에서 망 소유 형태 표기를 찾은 기술은 LoRaWAN뿐이다.
- 데이터 속도와 이동성, 음성: 연결 모드 핸드오버와 VoLTE 표기는 LTE-M에만 있다. 최대 속도는 정의가 서로 다른 값이다. 다만 LTE-M을 반이중 FDD 375 kbps로 보아도 LTE-M, NB-IoT, LoRaWAN 순서는 같다.
- 최대 결합 손실: 이번에 연 문서에서 MCL 절대값을 확인한 기술은 NB-IoT(164 dB, 연구 목표값)뿐이다. LTE-M은 TR 36.888의 표 값을 추출하지 못해 절대값을 싣지 않았다. LoRaWAN은 5절처럼 감도와 EIRP를 가정해 계산한 경로 손실만 있다. 이 차이는 문서 확인 범위의 차이이고 커버리지 비교가 아니다.

## 8. AI와 사람의 역할

이 글은 AI 에이전트와 함께 만들었다. 에이전트는 명세와 보고서 원문을 내려받아 항목별 값을 찾고, 조건과 함께 표로 옮기고, 예제 스크립트를 실행했다. 3GPP TR 두 건은 문서에서 표 값을 뽑지 못해 본문 서술에 나온 숫자만 썼다. 표의 값을 원문과 대조하는 일과 조건이 다른 값을 한 줄에 둘지 정하는 일은 사람이 확인할 몫이다.

글 밖에서 남는 일도 있다. 국내 NB-IoT, LTE-M 대역과 요금은 통신사 공식 자료로 확인해야 한다. 경로 손실 지수와 단말 대기 전류는 설치 지점과 실제 보드에서 재야 한다. 5절과 6절의 숫자는 그 측정값을 넣을 틀이다.

## 참고 자료

- LoRa Alliance, LoRaWAN 1.0.3 Specification, https://lora-alliance.org/wp-content/uploads/2020/11/lorawan1.0.3.pdf
- LoRa Alliance, RP002-1.0.3 LoRaWAN Regional Parameters, https://lora-alliance.org/wp-content/uploads/2021/05/RP002-1.0.3-FINAL-1.pdf
- LoRa Alliance, About LoRaWAN, https://lora-alliance.org/about-lorawan/
- 3GPP, Standardization of NB-IOT completed, https://www.3gpp.org/news-events/3gpp-news/nb-iot-complete
- 3GPP TR 45.820 V13.1.0, Cellular system support for ultra-low complexity and low throughput Internet of Things (CIoT), https://www.3gpp.org/ftp/Specs/archive/45_series/45.820/45820-d10.zip
- 3GPP TR 36.888 V12.0.0, Study on provision of low-cost Machine-Type Communications (MTC) User Equipments (UEs) based on LTE, https://www.3gpp.org/ftp/Specs/archive/36_series/36.888/36888-c00.zip
- GSMA, Mobile IoT Deployment Guide (February 2026), https://www.gsma.com/solutions-and-impact/technologies/internet-of-things/wp-content/uploads/2026/05/Mobile-IoT-Deployment-Guide-digital-new.pdf
- GSMA, CLP.28 NB-IoT Deployment Guide to Basic Feature set Requirements v1.0, https://www.gsma.com/newsroom/wp-content/uploads/CLP.28-v1.0.pdf
- GSMA, CLP.29 LTE-M Deployment Guide to Basic Feature Set Requirements v2.0, https://www.gsma.com/newsroom/wp-content/uploads//CLP.29-v2.0.pdf
- Semtech, SX1276/77/78/79 Datasheet Rev. 4 (유통사 보관본), https://cdn-shop.adafruit.com/product-files/3179/sx1276_77_78_79.pdf
- Y.-P. E. Wang 등, A Primer on 3GPP Narrowband Internet of Things (NB-IoT), arXiv:1606.04171, https://arxiv.org/abs/1606.04171
- U. Raza 등, Low Power Wide Area Networks: An Overview, arXiv:1606.07360, https://arxiv.org/abs/1606.07360
