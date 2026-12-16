#!/usr/bin/env python3
"""Structural invariants of extremal witnesses. Plain enumeration, no solver."""
import itertools, json, sys
from collections import Counter

def analyze(g):
    owners,succ,util=g["owners"],g["succ"],g["util"]; m=len(owners); T=4; n=max(owners)+1
    def path(s):
        v=0; p=[0]
        for _ in range(m+2):
            if v>=m: break
            v=succ[v][s[v]]; p.append(v)
        return p
    def out(s):
        p=path(s); return p[-1]-m if p[-1]>=m else T
    def U(i,o): return 0 if o==T else util[i][o]
    sits=list(itertools.product([0,1],repeat=m)); nes=[]
    for s in sits:
        o=out(s); imp=False
        for i in range(n):
            mine=[v for v in range(m) if owners[v]==i]
            for alt in itertools.product([0,1],repeat=len(mine)):
                d=list(s)
                for v,b in zip(mine,alt): d[v]=b
                if U(i,out(tuple(d)))>U(i,o): imp=True
        if not imp: nes.append(s)
    maj=max(range(n),key=lambda i:owners.count(i))
    mine=[v for v in range(m) if owners[v]==maj]; others=[v for v in range(m) if owners[v]!=maj]
    slices={}
    for ob in itertools.product([0,1],repeat=len(others)):
        vals=[]
        for alt in itertools.product([0,1],repeat=len(mine)):
            s=[0]*m
            for v,b in zip(others,ob): s[v]=b
            for v,b in zip(mine,alt): s[v]=b
            vals.append(out(tuple(s)))
        slices[ob]={"maj_best_util":max(U(maj,o) for o in vals),
                    "term0_realized":0 in vals,
                    "NE_in_slice":sum(1 for s in nes if tuple(s[v] for v in others)==ob)}
    # majority-only forcing: alpha such that path visits only majority positions
    forcing=[]
    for alt in itertools.product([0,1],repeat=len(mine)):
        outs=set(); only=True
        for ob in itertools.product([0,1],repeat=len(others)):
            s=[0]*m
            for v,b in zip(others,ob): s[v]=b
            for v,b in zip(mine,alt): s[v]=b
            p=path(tuple(s)); outs.add(out(tuple(s)))
            if any(v<m and owners[v]!=maj for v in p): only=False
        if only: forcing.append((alt,tuple(outs)))
    return {
      "owners":owners,"succ":succ,"util":util,
      "NE":[("".join(map(str,s)),out(s),path(s)) for s in nes],
      "NE_outcomes":Counter(out(s) for s in nes),
      "term_edges":[(v,owners[v],succ[v][k]-m) for v in range(m) for k in range(2) if succ[v][k]>=m],
      "edges_to_term0":[(v,owners[v]) for v in range(m) for k in range(2) if succ[v][k]==m],
      "slices":{str(k):v for k,v in slices.items()},
      "slices_realizing_term0":sum(v["term0_realized"] for v in slices.values()),
      "maj_only_forcing":forcing,
      "outcome_counts":[sum(out(s)==a for s in sits) for a in range(T+1)],
    }

if __name__=="__main__":
    for fn in sys.argv[1:]:
        data=json.load(open(fn)); games=data if isinstance(data,list) else [data]
        print("==",fn)
        for g in games:
            if "succ" not in g: print(g.get("status")); continue
            a=analyze(g)
            print(json.dumps(a,default=str))
