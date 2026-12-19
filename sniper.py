import csv, sys
from collections import defaultdict
from statistics import mean

def scan(rows):
    groups=defaultdict(list)
    for r in rows: groups[r['symbol']].append(r)
    results=[]
    for symbol, bars in groups.items():
        bars.sort(key=lambda r:r['timestamp'])
        if len(bars)<21: continue
        recent=bars[-1]; history=bars[-21:-1]
        price=float(recent['close']); vol=float(recent['volume'])
        baseline=mean(float(b['volume']) for b in history)
        if baseline<=0 or not .5<=price<=20: continue
        ratio=vol/baseline
        resistance=max(float(b['high']) for b in history)
        if ratio<3 or price<=resistance: continue
        stop=float(recent['low'])
        if not 0<stop<price or (price-stop)/price>.05: continue
        results.append((symbol,price,ratio,stop,price+2*(price-stop)))
    return sorted(results,key=lambda r:r[2],reverse=True)

if __name__=='__main__':
    with open(sys.argv[1],newline='') as f: results=scan(csv.DictReader(f))
    print('OFFLINE WATCHLIST — no orders, no live data')
    for s,p,r,stop,target in results:
        print(f'{s}: close={p:.2f} volume_ratio={r:.2f} stop_reference={stop:.2f} 2R_reference={target:.2f}')
    if not results: print('No matching candidates')
