import sys
sys.path.insert(0, r"C:\Users\kbj\projects\blog\_meta\references\cl-02-onprem-vs-cloud-llm-cost")
import example as e
p=e.hourly_profile(); m=sum(p)/len(p)
for q in (.5,.95,.99):
    t=e.quantile(p,q); print(q, round(t,4), round(t/m,3), sum(1 for x in p if x>t+1e-12))
print(sorted(set(round(x,3) for x in p)))
