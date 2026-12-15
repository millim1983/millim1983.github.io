# -*- coding: utf-8 -*-
"""LPWAN 링크 버짓과 배터리 수명 어림 계산 (nw-03 글의 계산 절).

난수를 쓰지 않는 결정적 계산이다. 입력값의 출처는 주석에 적었다.
실행: python -X utf8 example.py
"""
import math

# ---------------------------------------------------------------------------
# 1. 수신 감도식 점검: S = -174 + 10log10(B) + NF + SNR_req
#    (식의 꼴은 3GPP TR 36.888 5.2.1.2절, TR 45.820 Table 5.1-1)
# ---------------------------------------------------------------------------
B_HZ = 125_000  # KR920-923 채널 대역폭 (RP002-1.0.3 Table 79)
# SX1276 데이터시트 Rev.4, RFS_L125_HF (125 kHz, 3.3 V, 25도, CR 4/6, PER 1%, 64바이트)
SENS_DBM = {7: -123, 8: -126, 9: -129, 10: -132, 11: -133, 12: -136}
# SX1276 데이터시트 Table 13, LoRa 복조기 요구 SNR
SNR_REQ_DB = {7: -7.5, 8: -10.0, 9: -12.5, 10: -15.0, 11: -17.5, 12: -20.0}

print("[1] 감도식으로 되짚은 잡음 지수 (B = 125 kHz)")
noise_floor = -174 + 10 * math.log10(B_HZ)
print(f"    열잡음 바닥 -174 + 10log10(B) = {noise_floor:.2f} dBm")
for sf in range(7, 13):
    nf = SENS_DBM[sf] - noise_floor - SNR_REQ_DB[sf]
    print(f"    SF{sf}: 감도 {SENS_DBM[sf]} dBm, 요구 SNR {SNR_REQ_DB[sf]:+.1f} dB -> NF = {nf:.2f} dB")

# ---------------------------------------------------------------------------
# 2. 최대 허용 경로 손실 L_max = P_tx + G_rx - S  (상향, 단말 -> 게이트웨이)
#    가정: 게이트웨이 수신 감도가 SX1276 표와 같다. 케이블 손실, 간섭 여유 0 dB.
# ---------------------------------------------------------------------------
P_TX_EIRP_DBM = 14  # KR920-923 단말 최대 EIRP, 922.1~923.3 MHz (RP002-1.0.3 Table 79)
F_HZ = 922.1e6      # KR920-923 기본 채널 중 하나 (RP002-1.0.3)
C = 299_792_458.0


def max_path_loss(sf, g_rx_dbi):
    return P_TX_EIRP_DBM + g_rx_dbi - SENS_DBM[sf]


def distance_km(l_db, n):
    """로그 거리 모델 L(d) = L0 + 10 n log10(d / 1 m), L0 = 1 m 자유 공간 손실."""
    l0 = 20 * math.log10(4 * math.pi * 1.0 * F_HZ / C)
    return 10 ** ((l_db - l0) / (10 * n)) / 1000.0


l0 = 20 * math.log10(4 * math.pi * 1.0 * F_HZ / C)
print()
print("[2] 상향 최대 허용 경로 손실과 거리 (EIRP 14 dBm, 922.1 MHz)")
print(f"    1 m 자유 공간 손실 L0 = {l0:.2f} dB")
for g_rx in (0, 6):
    for sf in (7, 12):
        lmax = max_path_loss(sf, g_rx)
        d2 = distance_km(lmax, 2.0)
        d35 = distance_km(lmax, 3.5)
        print(f"    G_rx {g_rx} dBi, SF{sf}: L_max = {lmax} dB, "
              f"거리 n=2.0 -> {d2:,.1f} km, n=3.5 -> {d35:.2f} km")

# ---------------------------------------------------------------------------
# 3. 전파 점유 시간 (SX1276 데이터시트 4.1.1.7절 식)
# ---------------------------------------------------------------------------
APP_BYTES = 20           # 가정: 응용 페이로드
OVERHEAD_BYTES = 13      # MHDR 1 + FHDR 7(FOpts 없음) + FPort 1 + MIC 4 (LoRaWAN 1.0.3 4장)
N_PREAMBLE = 8           # 가정: 프리앰블 설정값 (데이터시트 측정 조건의 레지스터 값)
CR = 1                   # 부호율 4/5


def t_sym_ms(sf):
    return (2 ** sf) / B_HZ * 1000.0


def time_on_air_ms(sf, phy_bytes):
    ts = t_sym_ms(sf)
    de = 1 if ts > 16.0 else 0   # 심볼 길이가 16 ms를 넘으면 LowDataRateOptimize
    ih, crc = 0, 1
    num = 8 * phy_bytes - 4 * sf + 28 + 16 * crc - 20 * ih
    n_payload = 8 + max(math.ceil(num / (4 * (sf - 2 * de))) * (CR + 4), 0)
    return (N_PREAMBLE + 4.25) * ts + n_payload * ts


print()
print(f"[3] 전파 점유 시간 (응용 {APP_BYTES}바이트 + 헤더 {OVERHEAD_BYTES}바이트, 125 kHz, CR 4/5)")
for sf in (7, 12):
    print(f"    SF{sf}: 심볼 {t_sym_ms(sf):.3f} ms, 점유 시간 {time_on_air_ms(sf, APP_BYTES + OVERHEAD_BYTES):.1f} ms")

# ---------------------------------------------------------------------------
# 4. 배터리 수명 (3GPP TR 45.820 5.4절 절차: 보고 1회 에너지 x 횟수 + 대기 에너지)
# ---------------------------------------------------------------------------
V = 3.3                  # SX1276 데이터시트 측정 전압
I_TX_MA = 28.0           # IDDT_L, RFOP = 13 dBm (SX1276 데이터시트 Table 10)
I_RX_MA = 10.3           # IDDR_L, Band 1(862~1020 MHz), BW 125 kHz (같은 표)
BATTERY_WH = 5.0         # TR 45.820 5.4절의 배터리 용량 가정
RX_SYMBOLS = 8           # 가정: 수신 창 하나를 심볼 8개 길이만큼 연다


def battery_years(sf, reports_per_day, i_sleep_ua, rx2_sf=12):
    t_tx = time_on_air_ms(sf, APP_BYTES + OVERHEAD_BYTES)
    # RX1은 상향과 같은 SF, RX2는 SF12(KR920-923 기본값 DR0, RP002-1.0.3 2.11.7절). 하향 수신은 없다고 가정.
    t_rx = RX_SYMBOLS * t_sym_ms(sf) + RX_SYMBOLS * t_sym_ms(rx2_sf)
    e_report_j = (I_TX_MA * V * t_tx + I_RX_MA * V * t_rx) / 1e6
    e_sleep_j = i_sleep_ua * 1e-6 * V * 86400
    e_day_j = e_report_j * reports_per_day + e_sleep_j
    years = BATTERY_WH * 3600 / e_day_j / 365
    i_avg_ua = e_day_j / 86400 / V * 1e6
    return t_tx, t_rx, e_report_j, e_sleep_j, i_avg_ua, years


print()
print("[4] 배터리 수명 상한 (5 Wh, 3.3 V, 자기방전·MCU 동작 전류·LBT 수신 제외, 둘째 수신 창 SF12)")
print("    SF  보고/일  대기uA  보고1회(mJ)  대기(J/일)  평균전류(uA)  상한(년)")
for sf in (7, 12):
    for rpd in (1, 12):
        for i_sleep in (2.0, 20.0):
            t_tx, t_rx, e_r, e_s, i_avg, yrs = battery_years(sf, rpd, i_sleep)
            print(f"    {sf:>2}  {rpd:>6}  {i_sleep:>6.0f}  {e_r * 1000:>10.2f}  {e_s:>9.3f}  {i_avg:>11.2f}  {yrs:>7.1f}")

# ---------------------------------------------------------------------------
# 5. 둘째 수신 창(RX2)의 SF 를 바꾼 경우: 보고 1회 에너지의 구성과 배율
# ---------------------------------------------------------------------------
print()
print("[5] 보고 1회 에너지 구성 (둘째 수신 창 SF12 와 SF7 비교)")
print("    둘째창  상향SF  송신(mJ)  첫창(mJ)  둘째창(mJ)  합계(mJ)")
totals = {}
for rx2 in (12, 7):
    for sf in (7, 12):
        e_tx = I_TX_MA * V * time_on_air_ms(sf, APP_BYTES + OVERHEAD_BYTES) / 1e3
        e_rx1 = I_RX_MA * V * RX_SYMBOLS * t_sym_ms(sf) / 1e3
        e_rx2 = I_RX_MA * V * RX_SYMBOLS * t_sym_ms(rx2) / 1e3
        totals[(rx2, sf)] = e_tx + e_rx1 + e_rx2
        print(f"    SF{rx2:<4}  SF{sf:<4}  {e_tx:>8.2f}  {e_rx1:>8.2f}  {e_rx2:>10.2f}  {totals[(rx2, sf)]:>8.2f}")
for rx2 in (12, 7):
    print(f"    둘째 창 SF{rx2}: SF12 / SF7 보고 1회 에너지 배율 = {totals[(rx2, 12)] / totals[(rx2, 7)]:.1f}")
print("    둘째 창 SF7, 대기 20 uA 일 때 수명 상한(년): "
      + ", ".join(f"SF{sf} {rpd}회/일 {battery_years(sf, rpd, 20.0, rx2_sf=7)[5]:.1f}"
                  for sf in (7, 12) for rpd in (1, 12)))
