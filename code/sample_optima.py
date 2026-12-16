#!/usr/bin/env python3
"""Sample extremal games in class S(owners,4) with #NE<=cap, random objective
for diversity. Model follows cp_variant.py (same directory) definitions."""
import argparse, itertools, json, random, time
from ortools.sat.python import cp_model

def sample(owners, cap, seed, require_terminals, time_limit=120):
    m=len(owners); T=4; n=max(owners)+1; V=m+T
    rng=random.Random(seed)
    model=cp_model.CpModel()
    succ=[[model.NewIntVar(0,V-1,f"s{v}_{k}") for k in range(2)] for v in range(m)]
    util=[]
    for i in range(n):
        u=[model.NewIntVar(1,T,f"u{i}_{a}") for a in range(T)]
        model.AddAllDifferent(u); util.append(u+[model.NewConstant(0)])
    for a in range(T): model.Add(util[0][a]==T-a)
    for v in range(m):
        i=owners[v]; model.Add(succ[v][0]<m)
        for k in range(2):
            for a in range(T):
                b=model.NewBoolVar(f"t{v}_{k}_{a}")
                model.Add(succ[v][k]==m+a).OnlyEnforceIf(b)
                model.Add(succ[v][k]!=m+a).OnlyEnforceIf(b.Not())
                model.Add(util[i][a]>=2).OnlyEnforceIf(b)
                model.Add(util[i][a]<=T-1).OnlyEnforceIf(b)
    level=[model.NewIntVar(1,m,f"l{v}") for v in range(m)]
    for v in range(m):
        opts=[]
        for k in range(2):
            bt=model.NewBoolVar(f"dt{v}_{k}")
            model.Add(succ[v][k]>=m).OnlyEnforceIf(bt)
            model.Add(succ[v][k]<m).OnlyEnforceIf(bt.Not())
            model.Add(level[v]==1).OnlyEnforceIf(bt); opts.append(bt)
            for w in range(m):
                bw=model.NewBoolVar(f"d{v}_{k}_{w}")
                model.Add(succ[v][k]==w).OnlyEnforceIf(bw)
                model.Add(succ[v][k]!=w).OnlyEnforceIf(bw.Not())
                sel=model.NewBoolVar(f"ds{v}_{k}_{w}")
                model.AddImplication(sel,bw)
                model.Add(level[w]<level[v]).OnlyEnforceIf(sel); opts.append(sel)
        model.Add(sum(opts)>=1)
    situations=list(itertools.product([0,1],repeat=m)); outcome={}
    for si,sigma in enumerate(situations):
        chosen=[succ[v][sigma[v]] for v in range(m)]+[model.NewConstant(m+a) for a in range(T)]
        pos=model.NewConstant(0)
        for t in range(m+1):
            nxt=model.NewIntVar(0,V-1,f"p{si}_{t}")
            model.AddElement(pos,chosen,nxt); pos=nxt
        out=model.NewIntVar(0,T,f"o{si}"); is_term=model.NewBoolVar(f"it{si}")
        model.Add(pos>=m).OnlyEnforceIf(is_term); model.Add(pos<m).OnlyEnforceIf(is_term.Not())
        model.Add(out==pos-m).OnlyEnforceIf(is_term); model.Add(out==T).OnlyEnforceIf(is_term.Not())
        outcome[si]=out
    U={}
    for si in range(len(situations)):
        for i in range(n):
            u=model.NewIntVar(0,T,f"U{si}_{i}"); model.AddElement(outcome[si],util[i],u); U[si,i]=u
    ne_vars=[]; pos_of=[[v for v in range(m) if owners[v]==i] for i in range(n)]
    for si,sigma in enumerate(situations):
        witnesses=[]
        for i in range(n):
            for alt in itertools.product([0,1],repeat=len(pos_of[i])):
                dev=list(sigma)
                for v,b in zip(pos_of[i],alt): dev[v]=b
                if tuple(dev)==sigma: continue
                di=situations.index(tuple(dev)); w=model.NewBoolVar(f"w{si}_{i}_{di}")
                model.Add(U[di,i]>=U[si,i]+1).OnlyEnforceIf(w)
                model.Add(U[di,i]<=U[si,i]).OnlyEnforceIf(w.Not()); witnesses.append(w)
        isne=model.NewBoolVar(f"ne{si}")
        model.Add(sum(witnesses)==0).OnlyEnforceIf(isne)
        model.Add(sum(witnesses)>=1).OnlyEnforceIf(isne.Not()); ne_vars.append(isne)
    for a in require_terminals:
        hits=[]
        for si in range(len(situations)):
            h=model.NewBoolVar(f"h{a}_{si}")
            model.Add(outcome[si]==a).OnlyEnforceIf(h); model.Add(outcome[si]!=a).OnlyEnforceIf(h.Not()); hits.append(h)
        model.Add(sum(hits)>=1)
    model.Add(sum(ne_vars)<=cap)
    # random linear objective over succ/util for diverse optima
    terms=[]
    for v in range(m):
        for k in range(2): terms.append(rng.randint(-20,20)*succ[v][k])
    for i in range(n):
        for a in range(T): terms.append(rng.randint(-20,20)*util[i][a])
    model.Minimize(sum(terms))
    solver=cp_model.CpSolver(); solver.parameters.max_time_in_seconds=float(time_limit)
    solver.parameters.num_search_workers=8; solver.parameters.random_seed=seed
    t0=time.time(); status=solver.Solve(model); dt=time.time()-t0
    res={"status":solver.StatusName(status),"seconds":round(dt,2),"seed":seed,"owners":owners,"T":T,"cap":cap,"require_terminals":require_terminals}
    if status in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        res["succ"]=[[int(solver.Value(succ[v][k])) for k in range(2)] for v in range(m)]
        res["util"]=[[int(solver.Value(util[i][a])) for a in range(T)] for i in range(n)]
        res["outcomes"]=[int(solver.Value(outcome[si])) for si in range(len(situations))]
        res["NE_count"]=int(sum(solver.Value(x) for x in ne_vars))
    return res

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("--owners",required=True); ap.add_argument("--cap",type=int,required=True)
    ap.add_argument("--seeds",default="1"); ap.add_argument("--require",default="0,1,2,3"); ap.add_argument("--time",type=int,default=120); ap.add_argument("--out",required=True)
    a=ap.parse_args(); owners=[int(x) for x in a.owners.split(",")]
    req=[int(x) for x in a.require.split(",")] if a.require else []
    out=[]
    for seed in [int(x) for x in a.seeds.split(",")]:
        r=sample(owners,a.cap,seed,req,a.time); print(seed,r["status"],r["seconds"],r.get("NE_count"),flush=True); out.append(r)
    json.dump(out,open(a.out,"w"),indent=1)
