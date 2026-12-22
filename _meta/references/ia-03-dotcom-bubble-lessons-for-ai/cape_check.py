"""Shiller ie_data.xls 에서 CAPE 정의를 재계산해 대조하고 요약 통계를 낸다.
usage: python cape_check.py <ie_data.xls> <pkg_dir>
"""
import sys
sys.path.insert(0, sys.argv[2])
import xlrd

wb = xlrd.open_workbook(sys.argv[1])
sh = wb.sheet_by_name("Data")
rows = []
for r in range(8, sh.nrows):
    v = sh.row_values(r)
    try:
        d = float(v[0])
        rp = float(v[7])
        re_ = float(v[10])
    except Exception:
        continue
    cape = v[12] if isinstance(v[12], float) else None
    rows.append((round(d, 2), rp, re_, cape))

print("first", rows[0][0], "last", rows[-1][0], "n", len(rows))
idx = {d: i for i, (d, _, _, _) in enumerate(rows)}
for target in (1999.12, 2000.03, 2002.1):
    i = idx[target]
    avg_e = sum(x[2] for x in rows[i - 120:i]) / 120
    print(target, "file CAPE %.2f" % rows[i][3], "recalc realP/avg(realE prev 120m) %.2f" % (rows[i][1] / avg_e),
          "realP %.2f avgE %.2f" % (rows[i][1], avg_e))
capes = [(d, c) for d, _, _, c in rows if c is not None]
vals = [c for _, c in capes]
print("CAPE n", len(vals), "from", capes[0][0], "to", capes[-1][0])
print("mean %.2f" % (sum(vals) / len(vals)))
s = sorted(vals)
print("median %.2f" % s[len(s) // 2])
mx = max(capes, key=lambda t: t[1])
print("max", mx)
pre = [(d, c) for d, c in capes if d < 1997.0]
mp = max(pre, key=lambda t: t[1])
print("max before 1997", mp)
print("months >= 40:", [d for d, c in capes if c >= 40][:3], "...", len([1 for d, c in capes if c >= 40]))
# trailing 1-yr P/E at same dates: P / E (nominal)
for target in (1999.12, 2002.1):
    r = None
    for rr in range(8, sh.nrows):
        v = sh.row_values(rr)
        try:
            if round(float(v[0]), 2) == target:
                r = v
                break
        except Exception:
            pass
    print(target, "P %.2f E %.2f P/E %.2f" % (r[1], r[3], r[1] / r[3]))
