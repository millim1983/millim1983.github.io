# -*- coding: utf-8 -*-
"""GPU 공유와 대기 시간: M/M/c 대기행렬 계산 예 (가정값 기반).

가정
- 작업 도착: 포아송 과정, 네 팀이 시간당 0.75건씩 모두 lam = 3건
- 작업 길이: 지수분포, GPU 1장을 통째로 쓸 때 평균 1/mu 시간
- 선착순(FIFO), 선점 없음, 대기열 길이 제한 없음
- 처리 단위: 동시에 작업 1건을 처리하는 단위(대기행렬 용어로 server). GPU 1장 또는 GPU 조각 1개
- GPU 1장을 k 조각으로 나누면 처리 단위는 c*k 개, 조각 1개의 처리 속도는 통째 GPU 의 s 배
- s 는 옆 조각이 바쁘든 비든 같은 상수(고정 분할 가정)
"""
import math
import random


def erlang_c(c, a):
    """도착한 작업이 기다려야 할 확률. a = lam/mu (제공 부하), c = 처리 단위 수."""
    rho = a / c
    if rho >= 1:
        return float("nan")
    head = sum(a ** n / math.factorial(n) for n in range(c))
    top = a ** c / math.factorial(c) / (1 - rho)
    return top / (head + top)


def mmc(lam, mu, c):
    """(이용률, 대기 확률, 평균 대기 시간 Wq, 평균 체류 시간 W)"""
    a = lam / mu
    rho = a / c
    if rho >= 1:
        return rho, float("nan"), float("inf"), float("inf")
    pw = erlang_c(c, a)
    wq = pw / (c * mu - lam)
    return rho, pw, wq, wq + 1 / mu


def simulate(lam, mu, c, n_jobs, seed):
    """M/M/c FIFO 이산 사건 시뮬레이션. 앞 10% 는 버리고 평균 대기 시간을 낸다."""
    rng = random.Random(seed)
    free_at = [0.0] * c
    t = 0.0
    waits = []
    for _ in range(n_jobs):
        t += rng.expovariate(lam)
        i = min(range(c), key=lambda j: free_at[j])
        start = max(t, free_at[i])
        free_at[i] = start + rng.expovariate(mu)
        waits.append(start - t)
    cut = n_jobs // 10
    w = waits[cut:]
    return sum(w) / len(w)


def break_even_s(lam, mu, c, k):
    """k 분할의 평균 체류가 분할하지 않은 공용 풀과 같아지는 조각 속도 s (이분법)."""
    target = mmc(lam, mu, c)[3]
    lo, hi = lam / (c * k * mu) + 1e-9, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if mmc(lam, mu * mid, c * k)[3] > target:
            lo = mid
        else:
            hi = mid
    return hi


def row(name, lam, mu, c):
    rho, pw, wq, w = mmc(lam, mu, c)
    print(f"  {name:<34} c={c:<2} 이용률 {rho:.3f}  대기확률 {pw:.3f}  "
          f"평균대기 {wq * 60:7.1f}분  평균체류 {w * 60:7.1f}분")


LAM = 3.0   # 시간당 도착 작업 수 (가정, 네 팀 x 0.75건)
MU = 1.0    # GPU 1장 통째 사용 시 시간당 완료 작업 수 (가정, 평균 1시간)
C = 4       # 물리 GPU 수 (가정)

print("== 1. 전용 배정과 공용 풀 (GPU 4장, 도착 시간당 3건, 평균 작업 1시간) ==")
row("팀별 전용 M/M/1 x 4 (팀당 0.75건)", LAM / C, MU, 1)
row("공용 풀 M/M/4", LAM, MU, C)

print("== 2. GPU 1장을 2조각으로 고정 분할한 경우 (처리 단위 8개), 조각 속도 s 별 ==")
for s in (1.0, 0.7, 0.5, 3 / 7, 0.4):
    row(f"2분할, 조각 속도 s={s:.2f}", LAM, MU * s, C * 2)
print(f"  2분할 평균체류가 공용 풀 M/M/4 와 같아지는 s = {break_even_s(LAM, MU, C, 2):.3f}")

print("== 3. 도착률을 바꾼 경우: 평균 체류(분)와 같아지는 s ==")
for lam in (1.0, 2.0, 3.0, 3.6, 3.9):
    _, _, _, w4 = mmc(lam, MU, C)
    _, _, _, w8 = mmc(lam, MU * 0.5, C * 2)
    print(f"  도착 {lam:.1f}건/시간  M/M/4 {w4 * 60:6.1f}  2분할(s=0.50) {w8 * 60:6.1f}  "
          f"같아지는 s {break_even_s(lam, MU, C, 2):.3f}")

print("== 4. 식 검산: 시뮬레이션 (seed 42, 작업 200,000건, 앞 10% 제외) ==")
_, _, wq4, _ = mmc(LAM, MU, C)
sim = simulate(LAM, MU, C, 200_000, 42)
print(f"  공용 풀 M/M/4 평균대기  식 {wq4 * 60:.1f}분  시뮬레이션 {sim * 60:.1f}분")
