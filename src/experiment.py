import argparse,csv,statistics
from pathlib import Path
from .model import Battery,generate
from .agents import Coordinator

STRATEGIES=('no_battery','self_consumption','coordinated')
def simulate(rows,strategy,battery=None):
    b=battery or Battery(); c=Coordinator(b); soc=0.; history=[]; log=[]
    for t,(load,solar,price) in enumerate(rows):
        req=c.request(strategy,soc,load,solar,price,history,t%24)
        flow,soc=b.dispatch(soc,req)
        net=load-solar+flow
        imp=max(0,net); export=max(0,-net)
        log.append(dict(hour=t,load=load,solar=solar,price=price,battery_flow=flow,soc=soc,grid_import=imp,export=export,cost=imp*price))
        history.append((load,solar,price))
    # No export credit and no terminal SOC credit; disclose ending SOC.
    return dict(cost=sum(r['cost'] for r in log),grid_import=sum(r['grid_import'] for r in log),peak_import=max((r['grid_import'] for r in log),default=0),export=sum(r['export'] for r in log),ending_soc=soc),log

def write_csv(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def main():
    p=argparse.ArgumentParser(); p.add_argument('--seeds',type=int,default=30); p.add_argument('--days',type=int,default=7); p.add_argument('--out',type=Path,default=Path('results')); a=p.parse_args()
    if min(a.seeds,a.days)<1: p.error('positive seeds and days required')
    a.out.mkdir(parents=True,exist_ok=True); runs=[]
    for scale in (.5,1.,1.5):
        for seed in range(a.seeds):
            rows=generate(seed,a.days,scale)
            for strategy in STRATEGIES:
                metrics,log=simulate(rows,strategy); runs.append(dict(solar_scale=scale,seed=seed,strategy=strategy,**metrics))
                if scale==1 and seed==0 and strategy=='coordinated': write_csv(a.out/'example_dispatch.csv',log)
    summary=[]
    for scale in (.5,1.,1.5):
        for strategy in STRATEGIES:
            group=[r for r in runs if r['solar_scale']==scale and r['strategy']==strategy]
            summary.append(dict(solar_scale=scale,strategy=strategy,**{k:statistics.mean(r[k] for r in group) for k in ('cost','grid_import','peak_import','export','ending_soc')}))
    write_csv(a.out/'runs.csv',runs); write_csv(a.out/'summary.csv',summary)
    for row in summary: print(row)
if __name__=='__main__': main()
