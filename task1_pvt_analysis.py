"""Task 1 PVT-B analysis. Run: python task1_pvt_analysis.py [raw_file]"""
import csv, math, statistics as st, sys
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('pvtb.data.2026-115034575.txt')
rows=[list(map(int,l.split())) for l in p.read_text().splitlines() if l.strip()]
assert all(len(r)==10 for r in rows), 'Expected ten columns'
# PsyToolkit export: trial, status, delay, elapsed, interval, RT, running mean, count, cumulative lapses, cumulative false starts.
# Column mapping inferred from this export; verify against the original experiment script.
rt=[r[5] for r in rows if r[1] in (1,3) and r[5]>=100]
false=sum(r[1]==2 or r[5]<100 for r in rows)
normal=[r for r in rt if r<500]; lapses=len(rt)-len(normal)
s=sorted(1000/r for r in rt); k=math.ceil(len(s)*.1)
def mean(x): return st.mean(x) if x else None
def pct(x,q):
    if not x:return None
    i=(len(x)-1)*q; a=math.floor(i); b=math.ceil(i); return x[a]+(x[b]-x[a])*(i-a)
def rate(a,b):return 100*a/b if b else None
metrics=[('Total trials',len(rows),'trials'),('Valid RT trials',len(rt),'trials'),('Normal trials',len(normal),'trials'),('Error trials',false+lapses,'trials'),('False starts',false,'trials'),('Lapses',lapses,'trials'),('Normal response rate',rate(len(normal),len(rows)),'%'),('Lapse rate',rate(lapses,len(rt)),'%'),('Mean RT',mean(rt),'ms'),('Median RT',st.median(rt) if rt else None,'ms'),('Minimum RT',min(rt) if rt else None,'ms'),('Maximum RT',max(rt) if rt else None,'ms'),('1/RT',mean(s),'s^-1'),('1/RT500',mean([1000/r for r in normal]),'s^-1'),('1/RT Variability',pct(s,.9)-pct(s,.1) if s else None,'s^-1'),('False RT',rate(false,len(rt)),'%'),('Fastest 10%',mean(s[-k:]) if k else None,'s^-1'),('Slowest 10%',mean(s[:k]),'s^-1')]
with p.with_name('task1_pvt_summary.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(['Metric','Value','Unit']);w.writerows(metrics)
for name,value,unit in metrics: print(f'{name}: {value:.4f} {unit}' if value is not None else f'{name}: N/A')
with p.with_name('task1_pvt_trials.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(['Trial','Status','Elapsed_ms','RT_ms','Classification','Reciprocal_RT_s_inv']);
    for r in rows:
        t=r[5]; bad=r[1]==2 or t<100; w.writerow([r[0],r[1],r[3],t,'False start' if bad else 'Lapse' if t>=500 else 'Normal',None if bad else 1000/t])
