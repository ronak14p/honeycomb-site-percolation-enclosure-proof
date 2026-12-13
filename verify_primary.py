"""Exact local comparison certificate. Run from the lane directory."""
from fractions import Fraction as Q
from itertools import product
from copy import deepcopy
import json

def check(ok):
    if not ok:
        raise ValueError("certificate mismatch")

def wirings(w=(0,)):
    if len(w)==8:
        yield w
    else:
        for v in range(max(w)+2):
            yield from wirings(w+(v,))

# Delete the three A vertices. The six loose ends are numbered 0..5.
# Reinsert open A vertices as edges on the quotient by exterior components.
def classify(w, mask):
    labels=list(w)
    for i in range(3):
        if mask>>i&1:
            u,v=labels[2*i:2*i+2]
            labels=[u if x==v else x for x in labels]
    s,t=labels[-2:]
    if s==t:
        return ()
    return tuple(0 if not mask>>i&1 else
                 1 if labels[2*i]==s else 2 if labels[2*i]==t else 0
                 for i in range(3))

def geometry(c):
    d=list(map(tuple,c["offsets"]))
    check(set(d)=={(0,0),(1,0),(0,1)})
    # Each B sees three translated A cells. Six other B sites are distinct.
    check({(x-u,y-v) for x,y in d for u,v in d if (x,y)!=(u,v)}
          =={(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)})
    # Upper bounds for inverse images. Each active neighbor in a
    # single-contact target needs at least one functioning exit.
    for bits in product((0,1),repeat=4):
        if max(bits[:2]) and max(bits[2:]):
            check(bits.count(0)<=c["capacities"][1])
    for mask in range(8):
        if mask.bit_count()>=2:
            check(3-mask.bit_count()<=c["capacities"][0])
    n=0
    for w in wirings():
        n+=1
        r=classify(w,7)
        if not (1 in r and 2 in r and 0 not in r):
            continue
        repeated=1 if r.count(1)==2 else 2
        pair=[i for i in range(3) if r[i]==repeated]
        reductions=[]
        for i in pair:
            expected=list(r)
            expected[i]=0
            if classify(w,7^(1<<i))==tuple(expected):
                reductions.append(i)
        check(len(reductions)>=1)
        if len(reductions)==1:
            j=reductions[0]
            i=next(k for k in pair if k!=j)
            x=w[5+repeated]
            arms=w[2*i:2*i+2]
            check(arms.count(x)==1)
            y=next(a for a in arms if a!=x)
            check(y in w[2*j:2*j+2] and x not in w[2*j:2*j+2])
            # Even isolating EVERY port in the intermediate component works.
            z=tuple(8+k if a==y else a for k,a in enumerate(w))
            check(classify(z,7)==classify(w,7^(1<<j)))
    check(n==c["wiring_count"])
    return n

def audit(c):
    check(c["scale"]==10**6 and c["capacities"]==[1,2])
    check(c["lower"][0]==677795 and c["upper"][0]==717330)
    out=[]
    for name in ("lower","upper"):
        p,b=[Q(v,c["scale"]) for v in c[name]]
        check(0<p<b<1)
        check(3*b*b-b**3>1)
        all3=none=one=two=Q(0)
        for bits in product((0,1),repeat=3):
            k=sum(bits)
            wt=b**k*(1-b)**(3-k)
            if k==3: all3+=p*wt
            if k<2: none+=p*wt
            if bits[0] and bits[1]: one+=wt
            if bits[0] and any(bits[1:]): two+=wt
        none+=1-p
        if name=="lower":
            gaps=(none-all3,one-p,two-p)
        else:
            a,h=Q(*c["site_charge"]),Q(*c["exit_charge"])
            check(0<h<a and a*p==1-p and 2*h*b==1-b)
            gaps=(all3-none,p-one,(a+h)*(p-one)+p-two)
        check(min(gaps)>0)
        out.append((name,*(str(x) for x in gaps)))
    return out,geometry(c)

bad=[("scale",0,999999),("lower",0,677796),("lower",1,820000),
     ("lower",1,830000),("upper",0,717329),("upper",1,794000),
     ("upper",1,796000),("site_charge",0,28268),("exit_charge",0,40970),
     ("capacities",1,1),("offsets",2,[1,0]),("wiring_count",0,4139)]
if __name__=="__main__":
    data=json.load(open("certificates/bounds.json"))
    print(audit(data))
    for key,i,v in bad:
        c=deepcopy(data)
        if type(c[key]) is list: c[key][i]=v
        else: c[key]=v
        try: audit(c)
        except ValueError: print("rejected",key,i,v)
        else: raise RuntimeError("accepted mutation")
    print("PASS primary")
