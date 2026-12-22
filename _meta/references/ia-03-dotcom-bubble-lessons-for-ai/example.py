"""ia-03 본문 계산값 재현. 입력값은 모두 evidence.md 의 출처 행에 있는 공시·통계 수치다.
실행: python -X utf8 example.py
"""

# 1. 나스닥 종합지수 종가 (FRED NASDAQCOM)
peak, trough = 5048.62, 1114.11
print("nasdaq decline %.1f%%" % ((1 - trough / peak) * 100))

# 2. 코스닥 (한국민족문화대백과사전, 2004년 10배 상향 뒤 단위)
k_peak, k_1999, k_2000 = 2834.4, 2561.4, 525.8
print("kosdaq 1999end->2000end %.1f%%" % ((1 - k_2000 / k_1999) * 100))
print("kosdaq peak->2000end %.1f%%" % ((1 - k_2000 / k_peak) * 100))

# 3. 연방기금금리 목표 (Fed Open Market Operations Archive)
print("fed hike bp", round((6.50 - 4.75) * 100), "/ 2001 cut bp", round((6.50 - 1.75) * 100))

# 4. Ritter IPO 조달액 (Table 1, 십억 달러)
print("ipo proceeds 1999+2000 %.2f" % (64.67 + 64.80))

# 5. Webvan 2000 (10-K, 천 달러)
print("webvan capex/sales %.0f%%" % (259755 / 178456 * 100))
print("webvan loss/sales %.2f" % (453289 / 178456))

# 6. 2026년 3분기 유형자산 취득, 매출, 영업현금흐름 (십억 달러, 각 사 실적 발표 현금흐름표)
#    Meta 는 발표문의 capital expenditures 34.91(금융리스 원금 0.964 포함)이 아니라 취득액 33.942 를 쓴다
q3 = {
    "Alphabet": (51.355, 127.577, 42.290),
    "Meta": (33.942, 64.60, 32.786),
    "Microsoft": (39.367, 92.3, 58.000),
    "Amazon": (77.259, 201.9, 42.422),
}
tc = tr = to = 0.0
for name, (capex, rev, ocf) in q3.items():
    print("%-9s capex/rev %.1f%%  ocf-capex %+.1f" % (name, capex / rev * 100, ocf - capex))
    tc += capex
    tr += rev
    to += ocf
print("sum capex %.1f rev %.1f ratio %.1f%%" % (tc, tr, tc / tr * 100))
print("sum ocf %.1f, ocf - capex %.1f" % (to, to - tc))

# 7. 장기부채 (십억 달러, 2025-12-31 -> 2026-09-30)
debt = {"Alphabet": (46.547, 125.102), "Amazon": (65.6, 173.1), "Meta": (58.744, 80.922)}
inc = 0.0
for name, (a, b) in debt.items():
    print("%-9s debt +%.1f (x%.2f)" % (name, b - a, b / a))
    inc += b - a
print("debt increase sum %.1f" % inc)

# 8. 대조: 잉여현금흐름
print("alphabet ttm fcf %.3f (ocf-capex) vs quarterly sum %.3f" % (179.551 - 159.804, 24.551 + 10.116 - 5.855 - 9.065))
print("meta q3 reported fcf %.2f (ocf - purchases - finance lease principal)" % (32.786 - 33.942 - 0.964))
print("amazon ttm fcf %.3f (ocf - purchases + sales/incentives, reported -42.4)" % (168.300 - 215.192 + 4.535))

# 8-1. Amazon 2001 연간 순손실 = 누적 결손 증가분 (천 달러)
print("amazon 2001 net loss", 2860578 - 2293301)

# 8-2. Goldfarb 외: 생존 기업 중 피인수 57개 / 표본 788개
print("acquired share %.1f%%" % (57 / 788 * 100))

# 9. Shiller 자료 (cape_check 결과 재기입): 1999.12 와 2002.10 의 12개월 P/E
print("trailing PE 1999.12 %.2f / 2002.10 %.2f" % (1428.68 / 48.17, 854.63 / 29.22))
print("earnings change %.1f%%" % ((29.22 / 48.17 - 1) * 100), "price change %.1f%%" % ((854.63 / 1428.68 - 1) * 100))
