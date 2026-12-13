"""Integer-only alternate check. Set partitions as disjoint bit masks."""
import json
from pathlib import Path

def require(test):
    if not test:
        raise ArithmeticError("invalid")

def covers(m):
    if not m:
        yield ()
        return
    first=m&-m
    rest=m^first
    sub=rest
    while True:
        for blocks in covers(rest^sub):
            yield (first|sub,)+blocks
        if not sub: break
        sub=(sub-1)&rest

def reach(parts,edges,seed):
    while True:
        old=seed
        for group in parts+edges:
            if seed&group: seed|=group
        if old==seed: return seed

def single(parts,edges):
    x=reach(parts,edges,64)
    y=reach(parts,edges,128)
    return not x&y and all(sum(bool(e&z) for e in edges)==1 for z in (x,y))

def exhaustive():
    count=double=series=0
    edges=(3,12,48)
    for blocks in covers(255):
        count+=1
        x=reach(blocks,edges,64)
        y=reach(blocks,edges,128)
        if x&y or (x|y)!=255 or x==64 or y==128: continue
        double+=1
        removable=[e for e in edges if single(blocks,tuple(f for f in edges if f!=e))]
        require(len(removable) in (1,2))
        if len(removable)==2: continue
        series+=1
        # Try every exit. Splitting any subset of the exterior component
        # must leave a single contact on each side, including the retained arm.
        found=False
        for part in blocks:
            if part&192 or part.bit_count()<2: continue
            for e in edges:
                if e==removable[0] or (part&e).bit_count()!=1: continue
                if not part&removable[0]: continue
                if not any(b&e and b&192 for b in blocks): continue
                remainder=tuple(b for b in blocks if b!=part)
                isolated=part&e
                if all(single(remainder+(isolated,)+split,edges)
                       for split in covers(part^isolated)):
                    found=True
        require(found)
    return count,double,series

def validate(c,n):
    d=c["scale"]
    require(d==1000000 and n==c["wiring_count"])
    # Incidence graph of up-triangles on a periodic triangular mesh.
    steps=c["offsets"]
    require(sorted(steps)==[[0,0],[0,1],[1,0]])
    faces=[{((i+u)%7,(j+v)%7) for u,v in steps}
           for i in range(7) for j in range(7)]
    for face in faces:
        require(sum(bool(face&f) for f in faces)==7)
        require(all(sum(v in f for f in faces)==3 for v in face))
    # Potential reverse moves on an S target, active arms 0 and 1.
    limits=[0,0]
    for live in range(64):
        if live&3 and live&12:
            limits[1]=max(limits[1],(15&~live).bit_count())
    for present in range(8):
        if present&3==3:
            limits[0]=max(limits[0],(7&~present).bit_count())
    require(c["capacities"]==limits)
    for key,sign,expected in [('upper',1,717330),('lower',-1,677795)]:
        m,r=c[key]
        require(m==expected and 0<m<r<d)
        require(3*r*r*d-r**3>d**3)
        # Mass units d^4 with A and its three incident bonds.
        triple=m*r**3
        pair=m*r*r*(d-r)
        empty=(d-m)*d**3+m*((d-r)**3+3*r*(d-r)**2)
        require(empty+triple+3*pair==d**4 and sign*(triple-empty)>0)
        # Mass units d^3 at the B being replaced.
        simple=m*d*d-r*r*d
        extra=r*r*(d-r)
        if sign<0:
            require(simple<0 and simple-extra<0)
        else:
            u,v=c["site_charge"]
            j,k=c["exit_charge"]
            require(min(u,v,j,k)>0 and u*k>j*v)
            require((u+v)*m==v*d and (2*j+k)*r==k*d)
            require(simple>0 and simple*(v*k+u*k+j*v)>extra*v*k)

if __name__=="__main__":
    raw=Path("certificates/bounds.json").read_text()
    n,doubles,chains=exhaustive()
    print("wirings",n,"double",doubles,"series",chains)
    validate(json.loads(raw),n)
    for before,after in [('677795','677790'),('823284','823000'),('823284','823500'),
                         ('717330','717300'),('795155','795154'),('795155','795200'),
                         ('28267','28266'),('318062','318061'),('[1,2]','[2,2]'),
                         ('[0,1]','[2,1]'),('4140','4141'),('1000000','999000')]:
        try: validate(json.loads(raw.replace(before,after)),n)
        except ArithmeticError: print("rejected",before,"->",after)
        else: raise RuntimeError("mutation survived: "+after)
    print("PASS independent")
