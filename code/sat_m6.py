#!/usr/bin/env python3
"""m=6 owners 2/2/2 independent reproduction via joint Boolean CNF.
Usage: python3 sat_m6.py K [cadical|glucose] [quotient]
Encoding is parametric in m (sat_joint.build_joint sets M=len(owners));
encoding validators were run at m=5 only — see docs/AUDIT.md."""
import sys, json
sys.path.insert(0, ".")
from sat_joint import solve_joint, build_joint
owners=[0,0,1,1,2,2]; K=int(sys.argv[1])
solver=sys.argv[2] if len(sys.argv)>2 else "cadical"
quotient=len(sys.argv)>3 and sys.argv[3]=="quotient"
res=solve_joint(owners,K,quotient,solver)
print(json.dumps(res,indent=1))
