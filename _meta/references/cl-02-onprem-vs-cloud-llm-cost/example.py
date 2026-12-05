# -*- coding: utf-8 -*-
"""온프레미스 GPU 서버와 LLM API 월 비용 비교, 손익분기 계산.
난수 없음. 모든 입력은 출처 값이거나 '가정'으로 표시한 값이다 (evidence.md 참고)."""
import math

HOURS_PER_MONTH = 8760 / 12          # 730시간

# ---- 온프레미스 입력 ----
BASE = dict(
    capex=300_000,        # 가정: GPU 8장 서버 1대 구매가(USD). 공식 가격 없음
    life_years=3,         # 가정: 감가상각 기간
    max_kw=10.2,          # NVIDIA DGX H100 사용자 가이드: 10.2 kW max
    avg_load=0.7,         # 가정: 평균 소비전력 / 최대전력
    pue=1.52,             # Uptime Institute 2026 조사 평균 PUE
    elec=0.0952,          # US EIA 산업용 평균 2026-09, USD/kWh
    space=1_500,          # 가정: 상면·회선 월 비용(USD)
    fte=0.25,             # 가정: 운영 인력 투입률
    wage=99_130,          # BLS 2025-05 네트워크·시스템 관리자 연 중위임금
    sw_per_gpu_year=4_500,  # NVIDIA AI Enterprise 1년 정가(GPU당)
    gpus=8,
    derate=0.5,           # 가정: 지연 목표 때문에 쓰는 최대 처리량 비율
)

# TensorRT-LLM perf-overview, Llama 3.3 70B FP8, H100, TP2 (2장 합계 출력 tokens/s)
WORKLOADS = {
    "A 대화형 (입력1000/출력1000)": dict(tp2_tput=4181.06, ratio=1.0),
    "B RAG형 (입력5000/출력500)": dict(tp2_tput=865.55, ratio=10.0),
}

# API 단가 (USD / 1M tokens): 입력, 출력, 캐시 읽기. 확인일 2026-12
APIS = {
    "gpt-6.1-terra":      (1.00, 5.00, 0.05),   # 모델 페이지, Batch는 50% 낮음 문구
    "Claude Haiku 4.5":   (1.00, 5.00, 0.10),
    "Gemini 3.6 Flash":   (0.75, 3.75, 0.075),
    "gpt-6.2-sol":        (2.00, 10.00, 0.10),
    "Claude Sonnet 5.5":  (2.00, 10.00, 0.10),
    "Gemini 4 Hydrogen":  (1.50, 7.50, 0.075),
}

# 클라우드 GPU 임대 (USD / GPU-hour), 확인일 2026-12
RENT = {
    "Lambda HGX H100 8x (셀프서브)": 4.59,
    "AWS p5.48xlarge (Capacity Block)": 5.970,
    "CoreWeave HGX H100 (온디맨드)": 64.56 / 8,
}


def monthly_fixed(p):
    dep = p["capex"] / (p["life_years"] * 12)
    power = p["max_kw"] * p["avg_load"] * p["pue"] * HOURS_PER_MONTH * p["elec"]
    staff = p["fte"] * p["wage"] / 12
    sw = p["gpus"] * p["sw_per_gpu_year"] / 12
    return dict(depreciation=dep, power=power, space=p["space"], staff=staff, software=sw)


def server_capacity(p, wl):
    """서버 1대 월 출력 토큰 처리 한도 (지연 목표 반영)."""
    replicas = p["gpus"] // 2
    tps = wl["tp2_tput"] * replicas * p["derate"]
    return tps, tps * 3600 * HOURS_PER_MONTH


def api_cost_per_mtok_out(api, ratio, hit=0.0, batch=1.0):
    pin, pout, pcache = api
    return (ratio * (hit * pcache + (1 - hit) * pin) + pout) * batch


# ---- 시간대별 수요 형태 (결정적 프로필) ----
def hourly_profile(days=30):
    hour_w = [0.1] * 24
    for h in range(9, 18):
        hour_w[h] = 1.0
    hour_w[8] = hour_w[18] = 0.6
    for h in range(19, 23):
        hour_w[h] = 0.3
    day_mult = [1.10, 1.00, 1.00, 0.95, 0.85]   # 월~금
    prof = []
    for d in range(days):
        wd = d % 7
        for h in range(24):
            v = hour_w[h] * day_mult[wd] if wd < 5 else 0.15
            if d == days - 1:          # 가정: 월말 마감일 하루는 낮 시간 수요 1.4배
                v *= 1.4
            prof.append(v)
    return prof


def quantile(xs, q):
    s = sorted(xs)
    pos = (len(s) - 1) * q
    lo, hi = math.floor(pos), math.ceil(pos)
    return s[lo] + (s[hi] - s[lo]) * (pos - lo)


EOK = 1e8   # 억 토큰
A = "A 대화형 (입력1000/출력1000)"
B = "B RAG형 (입력5000/출력500)"
LOW = (1.00, 5.00, 0.10)   # 저가 공통 단가: gpt-6.1-terra, Claude Haiku 4.5 (입력·출력 동일)
G36_2026 = APIS["Gemini 3.6 Flash"]
G36_2027 = (1.50, 7.50, 0.15)  # 2027-01-01부터 적용 단가


def evaluate(p, wl, api, k, hit=0.0, batch=1.0):
    """고정비 F, p 분위수 기준 1대 수용량, 서버 하한 단가, API 단가, 손익분기(없으면 None)."""
    F = sum(monthly_fixed(p).values())
    _, cap = server_capacity(p, wl)
    cap_k = cap / k
    floor = F / cap_k * 1e6
    u = api_cost_per_mtok_out(api, wl["ratio"], hit, batch)
    mstar = F / u * 1e6
    # 서버 N대 구간에서도 조건은 u >= floor 하나로 같다 (N F/u <= N cap_k)
    return F, cap_k, floor, u, (mstar if mstar <= cap_k else None)


def main():
    p = BASE
    f = monthly_fixed(p)
    F = sum(f.values())
    print("== 1. 서버 1대 월 고정비 (USD) ==")
    for key, v in f.items():
        print(f"  {key:12s} {v:10,.0f}")
    print(f"  {'total':12s} {F:10,.0f}")

    prof = hourly_profile()
    mean = sum(prof) / len(prof)
    stats = {"p50": quantile(prof, .5), "p95": quantile(prof, .95),
             "p99": quantile(prof, .99), "max": max(prof)}
    print("\n== 2. 시간대별 수요 형태 (평균 대비 배율) ==")
    print(f"  mean={mean:.4f}  " + "  ".join(f"{key}/mean={v/mean:.2f}" for key, v in stats.items()))
    print(f"  최댓값과 같은 시간 수 {sum(1 for x in prof if x == stats['max'])} / {len(prof)},"
          f" p95 초과 시간 수 {sum(1 for x in prof if x > stats['p95'])}")
    k99 = stats["p99"] / mean
    k95 = stats["p95"] / mean

    print("\n== 3. 서버 1대 처리 한도 (지연 계수 0.5 적용, 단위 억 출력토큰/월) ==")
    caps = {}
    for name, wl in WORKLOADS.items():
        tps, cap = server_capacity(p, wl)
        caps[name] = cap
        print(f"  {name}: 출력 {tps:,.0f} tok/s, 24시간 가동 한도 {cap/EOK:.1f}억,"
              f" p95 기준 수용 {cap/k95/EOK:.1f}억, p99 기준 수용 {cap/k99/EOK:.1f}억")

    print("\n== 3b. 서버를 p99 수용량까지 채웠을 때 서버 출력 1M당 단가 (하한, USD) ==")
    for name in WORKLOADS:
        print(f"  {name}: {F / (caps[name] / k99) * 1e6:6.2f}")

    print("\n== 4. API 단가 기준 손익분기 월 출력 토큰 (단위 억) ==")
    for name, wl in WORKLOADS.items():
        print(f"  [{name}]")
        for an, api in APIS.items():
            *_, u, mstar = evaluate(p, wl, api, k99)
            txt = f"{mstar/EOK:6.1f}억" if mstar else "  없음 (서버 하한 단가 > API 단가)"
            print(f"    {an:18s} 출력1M당 {u:6.2f} USD  손익분기 {txt}")

    print("\n== 5. 월 사용량별 비용 (워크로드 A, 저가 공통 단가, USD) ==")
    wl = WORKLOADS[A]
    cap_peak = caps[A] / k99
    u = api_cost_per_mtok_out(LOW, wl["ratio"])
    for m in [5, 10, 20, 30, 50, 80, 120]:
        mm = m * EOK
        n = max(1, math.ceil(mm / cap_peak))
        print(f"  {m:4d}억  API {mm/1e6*u:10,.0f}  서버 {n}대 {n*F:10,.0f}")

    print("\n== 6. 클라우드 GPU 임대 (8장 24시간 x 730시간) vs 서버 구매 ==")
    # 인력·소프트웨어는 임대해도 든다고 보고, 임대가 대신하는 전력·상면만 뺀다
    opex = f["power"] + f["space"]
    print(f"  서버 전력+상면 월 {opex:,.0f}")
    for rn, rate in RENT.items():
        rent = rate * 8 * HOURS_PER_MONTH
        payback = p["capex"] / (rent - opex)
        print(f"  {rn:34s} 월 {rent:9,.0f}  (임대료-전력·상면)로 구매가를 갚는 기간 {payback:5.1f}개월")

    print("\n== 7. 민감도: 워크로드 A, 저가 공통 단가 기준 손익분기 (억) ==")
    base_m = F / u * 1e6

    def be(**over):
        q = dict(BASE, **over)
        return sum(monthly_fixed(q).values()) / u * 1e6

    rows = [
        ("기준", base_m),
        ("감가상각 4년", be(life_years=4)),
        ("감가상각 5년", be(life_years=5)),
        ("구매가 25만 달러", be(capex=250_000)),
        ("구매가 40만 달러", be(capex=400_000)),
        ("전기요금 0.1427 (EIA 상업용)", be(elec=0.1427)),
        ("전기요금 2배 0.1904", be(elec=0.1904)),
        ("PUE 1.36 (용량가중)", be(pue=1.36)),
        ("운영 인력 1.0 FTE", be(fte=1.0)),
        ("소프트웨어 구독 0 (오픈소스만)", be(sw_per_gpu_year=0)),
    ]
    for label, v in rows:
        print(f"  {label:28s} {v/EOK:6.1f}억  ({(v/base_m-1)*100:+5.1f}%)")
    for label, kw in [("캐시 적중 50%", dict(hit=.5)), ("캐시 적중 90%", dict(hit=.9)),
                      ("배치 50% 할인", dict(batch=.5))]:
        uu = api_cost_per_mtok_out(LOW, wl["ratio"], **kw)
        v = F / uu * 1e6
        print(f"  {label:28s} {v/EOK:6.1f}억  ({(v/base_m-1)*100:+5.1f}%)")
    g26 = api_cost_per_mtok_out(G36_2026, 1.0)
    g27 = api_cost_per_mtok_out(G36_2027, 1.0)
    print(f"  Gemini 3.6 Flash 2026 단가 {F/g26*1e6/EOK:6.1f}억 -> 2027-01-01 단가 {F/g27*1e6/EOK:6.1f}억")

    print("\n== 7b. 워크로드 B, Gemini 3.6 Flash 기준: 조건별 손익분기 (p99 기준) ==")
    wb = WORKLOADS[B]
    cases = [
        ("기준 (2026 단가)", BASE, G36_2026),
        ("2027-01-01 단가", BASE, G36_2027),
        ("소프트웨어 구독 0", dict(BASE, sw_per_gpu_year=0), G36_2026),
        ("지연 계수 0.7", dict(BASE, derate=0.7), G36_2026),
        ("감가상각 5년", dict(BASE, life_years=5), G36_2026),
        ("구매가 40만 달러", dict(BASE, capex=400_000), G36_2026),
    ]
    for label, q, api in cases:
        Fq, capk, floor, uq, mstar = evaluate(q, wb, api, k99)
        txt = f"{mstar/EOK:6.1f}억 (1대 수용 {capk/EOK:.1f}억)" if mstar else "없음"
        print(f"  {label:20s} 서버 하한 {floor:6.2f}  API {uq:6.2f}  손익분기 {txt}")

    print("\n== 8. 시나리오 (여러 입력을 함께 변경, p99 기준) ==")
    scen = [
        ("불리", dict(BASE, capex=400_000, life_years=3, elec=0.1904, fte=1.0, derate=0.3)),
        ("기준", BASE),
        ("유리", dict(BASE, capex=250_000, life_years=5, sw_per_gpu_year=0, derate=0.7)),
    ]
    for label, q in scen:
        out = []
        for wname, api, aname in [(A, LOW, "A 저가"), (B, G36_2026, "B Gemini3.6Flash2026"),
                                  (B, LOW, "B 저가")]:
            Fq, capk, floor, uq, mstar = evaluate(q, WORKLOADS[wname], api, k99)
            txt = f"{mstar/EOK:.1f}억/{capk/EOK:.1f}억" if mstar else f"없음/{capk/EOK:.1f}억"
            out.append(f"{aname} {txt}")
        print(f"  {label}: F={sum(monthly_fixed(q).values()):,.0f}  " + "  ".join(out))
    print("  (표기: 손익분기/서버 1대 수용량)")

    print("\n== 9. 지연 계수별 서버 1대 p99 수용 월량 (워크로드 A) ==")
    for d in [0.3, 0.5, 0.7]:
        _, cap = server_capacity(dict(BASE, derate=d), wl)
        print(f"  지연 계수 {d:.1f}: {cap/k99/EOK:6.1f}억")


if __name__ == "__main__":
    main()
