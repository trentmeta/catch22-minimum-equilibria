#!/usr/bin/env python3
"""Joint Boolean CNF encoding (utilities as variables) for Catch-22 m=5.
Independent of CP-SAT model: one-hot successors/paths/outcomes/utilities,
stratified reachability, threshold utility vars G[si][i][t] = U_i>=t,
exact NE vars. Feasibility #NE<=K (labelled) or quotient NE count<=K."""
import itertools, json, sys, time, hashlib
sys.path.insert(0, ".")
from sat_verify import CNF, M, T, V
from pysat.solvers import Cadical153, Glucose3
from pysat.card import CardEnc, EncType

def build_joint(owners, K, quotient=False):
    global M, V
    M = len(owners); V = M + T
    n = max(owners) + 1
    f = CNF()
    S = {}
    for v in range(M):
        for k in range(2):
            vs = []
            for x in range(V):
                if k == 0 and x >= M: continue
                S[v,k,x] = f.var(f"S{v}_{k}_{x}"); vs.append(S[v,k,x])
            f.exactly_one(vs)
    for v in range(M):
        for x in range(M):
            for y in range(x):
                f.add(-S[v,0,x], -S[v,1,y])
    # utilities one-hot W[i][a][u], permutation; p0 fixed
    W = {}
    for i in range(n):
        for a in range(T):
            vs = []
            for u in range(1, T+1):
                W[i,a,u] = f.var(f"W{i}_{a}_{u}"); vs.append(W[i,a,u])
            f.exactly_one(vs)
        for u in range(1, T+1):
            f.exactly_one([W[i,a,u] for a in range(T)])
    for a in range(T):
        f.add(W[0,a,T-a])
    # terminal moves only to owner utility 2..3
    for v in range(M):
        i = owners[v]
        for k in range(2):
            for a in range(T):
                if (v,k,M+a) in S:
                    f.add(-S[v,k,M+a], -W[i,a,1])
                    f.add(-S[v,k,M+a], -W[i,a,T])
    # reachability stratified
    tmove = {}
    for v in range(M):
        tmove[v] = f.var(f"tmove{v}")
        terms = [S[v,k,x] for k in range(2) for x in range(M,V) if (v,k,x) in S]
        for t in terms: f.add(-t, tmove[v])
        f.add(-tmove[v], *terms)
    reach = {(v,d): f.var(f"reach{v}_{d}") for v in range(M) for d in range(1,M+1)}
    for v in range(M):
        f.add(-reach[v,1], tmove[v]); f.add(-tmove[v], reach[v,1])
        for d in range(2, M+1):
            auxs = []
            for k in range(2):
                for w in range(M):
                    a = f.var(f"raux{v}_{d}_{k}_{w}")
                    f.add(-a, S[v,k,w]); f.add(-a, reach[w,d-1])
                    f.add(-S[v,k,w], -reach[w,d-1], a)
                    auxs.append(a)
            f.add(-reach[v,d-1], reach[v,d])
            for a in auxs: f.add(-a, reach[v,d])
            f.add(-reach[v,d], reach[v,d-1], *auxs)
        f.add(reach[v,M])
    sigmas = list(itertools.product([0,1], repeat=M))
    O = {}
    for si, sigma in enumerate(sigmas):
        P = []
        for t in range(M+2):
            vs = [f.var(f"P{si}_{t}_{x}") for x in range(V)]
            f.exactly_one(vs); P.append(vs)
        f.add(P[0][0])
        for t in range(M+1):
            for v in range(M):
                for x in range(V):
                    if (v,sigma[v],x) in S:
                        f.add(-P[t][v], -S[v,sigma[v],x], P[t+1][x])
            for a in range(T):
                f.add(-P[t][M+a], P[t+1][M+a])
        for o in range(T):
            O[si,o] = f.var(f"O{si}_{o}")
            f.add(-O[si,o], P[M+1][M+o]); f.add(-P[M+1][M+o], O[si,o])
        O[si,T] = f.var(f"O{si}_{T}")
        for v in range(M): f.add(-P[M+1][v], O[si,T])
        f.add(-O[si,T], *[P[M+1][v] for v in range(M)])
        f.exactly_one([O[si,o] for o in range(T+1)])
    # G[si][i][t]: U_i(outcome si) >= t
    G = {}
    for si in range(len(sigmas)):
        for i in range(n):
            for t in range(1, T+1):
                g = f.var(f"G{si}_{i}_{t}"); G[si,i,t] = g
                hs = []
                for a in range(T):
                    for u in range(t, T+1):
                        h = f.var(f"h{si}_{i}_{t}_{a}_{u}")
                        f.add(-h, O[si,a]); f.add(-h, W[i,a,u]); f.add(-h, g)
                        f.add(-O[si,a], -W[i,a,u], h)
                        hs.append(h)
                f.add(-g, *hs)
    idx = {sg:i for i,sg in enumerate(sigmas)}
    NE = []
    for si, sigma in enumerate(sigmas):
        ne = f.var(f"NE{si}"); NE.append(ne)
        witnesses = []
        for i in range(n):
            mine = [v for v in range(M) if owners[v]==i]
            for alt in itertools.product([0,1], repeat=len(mine)):
                dev = list(sigma)
                for v,b in zip(mine,alt): dev[v]=b
                if tuple(dev)==sigma: continue
                di = idx[tuple(dev)]
                for t in range(1, T+1):
                    f.add(-ne, -G[di,i,t], G[si,i,t])
                    c = f.var(f"c{si}_{i}_{di}_{t}")
                    f.add(-c, G[di,i,t]); f.add(-c, -G[si,i,t])
                    witnesses.append(c)
        f.add(ne, *witnesses)
    for a in range(T):
        f.add(*[O[si,a] for si in range(len(sigmas))])
    counted = NE
    if quotient:
        coin = []
        for v in range(M):
            c = f.var(f"coin{v}"); eqs = []
            for x in range(M):
                e = f.var(f"coineq{v}_{x}")
                f.add(-e, S[v,0,x]); f.add(-e, S[v,1,x])
                f.add(-S[v,0,x], -S[v,1,x], e); eqs.append(e)
            for e in eqs: f.add(-e, c)
            f.add(-c, *eqs); coin.append(c)
        counted = []
        for si, sigma in enumerate(sigmas):
            canon = f.var(f"canon{si}")
            f.add(-canon, NE[si])
            blockers = [coin[v] for v in range(M) if sigma[v]==1]
            for b in blockers: f.add(-canon, -b)
            f.add(-NE[si], canon, *blockers)
            counted.append(canon)
    if K < len(counted):
        enc = CardEnc.atmost(lits=counted, bound=K, top_id=f.nv, encoding=EncType.seqcounter)
        f.clauses.extend(enc.clauses); f.nv = max(f.nv, enc.nv)
    return f, S, W, O, NE, sigmas

def solve_joint(owners, K, quotient=False, solver_name="cadical"):
    f, S, W, O, NE, sigmas = build_joint(owners, K, quotient)
    Solver = Cadical153 if solver_name=="cadical" else Glucose3
    t0 = time.time()
    with Solver(bootstrap_with=f.clauses) as s:
        sat = s.solve(); model = s.get_model() if sat else None
    res = {"owners":owners,"K":K,"quotient":quotient,"sat":bool(sat),
           "seconds":round(time.time()-t0,2),"vars":f.nv,"clauses":len(f.clauses),
           "cnf_sha256":hashlib.sha256(f.dimacs().encode()).hexdigest(),
           "solver":solver_name}
    if sat:
        pos = {x for x in model if x>0}
        res["succ"] = [[next(x for x in range(V) if S.get((v,k,x)) in pos)
                        for k in range(2)] for v in range(M)]
        res["util"] = [[next(u for u in range(1,T+1) if W[i,a,u] in pos)
                        for a in range(T)] for i in range(max(owners)+1)]
        res["NE_count_model"] = sum(1 for v in NE if v in pos)
        res["T"] = T
    return res

if __name__ == "__main__":
    owners = [int(x) for x in sys.argv[1].split(",")]
    K = int(sys.argv[2])
    rest = sys.argv[3:]
    quotient = "quotient" in rest
    solver = "glucose" if "glucose" in rest else "cadical"
    if "export" in rest:  # write DIMACS to stdout instead of solving
        f, *_ = build_joint(owners, K, quotient)
        sys.stdout.write(f.dimacs())
    else:
        print(json.dumps(solve_joint(owners, K, quotient, solver), indent=1))
