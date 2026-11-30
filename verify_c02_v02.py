"""Independent, finite exact checks of C02; not an infinite-percolation proof."""
from collections import Counter
from itertools import product, combinations
from random import Random
P = ['001011','010100','101010','101101','110011','110011']
Q = ['001100','010011','101011','101011','110010','110101']
def crosses(s,w):
    wet={i for i,b in enumerate(s) if b=='1'}; seen=wet & {0,w}; todo=list(seen)
    while todo:
        i=todo.pop()
        for j in wet-seen:
            if abs(i//w-j//w)+abs(i%w-j%w)==1:
                seen.add(j); todo.append(j)
    return bool(seen & {w-1,2*w-1})
def rects(w):
    for r in range(2):
        for t in range(r,2):
            for u in range(w):
                for v in range(u,w):
                    yield [i*w+j for i in range(r,t+1) for j in range(u,v+1)]
def check(A,B,w,k):
    nr=nm=0
    for I in rects(w):
        assert Counter(sum(x[i]=='1' for i in I) for x in A)==Counter(sum(x[i]=='1' for i in I) for x in B)
        nr+=1
    for d in range(1,k+1):
        for I in combinations(range(2*w),d):
            assert sum(all(x[i]=='1' for i in I) for x in A)==sum(all(x[i]=='1' for i in I) for x in B)
            nm+=1
    return nr,nm,[sum(crosses(x,w) for x in L) for L in (A,B)]
def gates(k):
    l=max(1,k-2); w=4+l; A=[]; B=[]
    for z in map(''.join,product('01',repeat=l)):
        same=z.count('1')%2==l%2
        for out,base in ((A,P if same else Q),(B,Q if same else P)):
            out.extend(x[:3]+'1'+z+x[3:]+'1'+'0'*l for x in base)
    return A,B,w

def conflict(a,b,R,S):
    d=[abs(a[i]-b[i]) for i in (0,1)]
    return max(d)<=6*R and any(abs(x-y)<S for x in d for y in (0,R,2*R))
def geometry(seeds,R,h,S):
    vertices=set(); edges=set()
    for x,y in seeds:
        near=[(u,v) for u,v in seeds if max(abs(u-x),abs(v-y))<=R]
        xs=sorted({x-R,x,x+R}|{u for u,v in near}); ys=sorted({y-R,y,y+R}|{v for u,v in near})
        vertices.update((u,y) for u in xs); vertices.update((x,v) for v in ys)
        edges.update(((a,y),(b,y)) for a,b in zip(xs,xs[1:])); edges.update(((x,a),(x,b)) for a,b in zip(ys,ys[1:]))
    regions={('v',v):(v[0]-h,v[0]+h,v[1]-h,v[1]+h) for v in vertices}
    for a,b in edges:
        assert max(abs(a[0]-b[0]),abs(a[1]-b[1]))>=S
        regions['e',(a,b)]=(a[0]+h+1,b[0]-h-1,a[1]-h,a[1]+h) if a[1]==b[1] else (a[0]-h,a[0]+h,a[1]+h+1,b[1]-h-1)
    for a,b in combinations(regions,2):
        x,y=regions[a],regions[b]
        d=max(0,x[0]-y[1],y[0]-x[1])+max(0,x[2]-y[3],y[2]-x[3])
        assert d>0
        intended=(a[0]=='v' and b[0]=='e' and a[1] in b[1]) or (b[0]=='v' and a[0]=='e' and b[1] in a[1])
        assert (d==1)==intended
    return regions

def main():
    assert check(P,Q,3,2)==(18,21,[2,0]); print('base: 18 rectangle laws, 21 singleton/pair all-one moments; crossing counts 2,0')
    for k in range(2,7):
        A,B,w=gates(k); nr,nm,c=check(A,B,w,k); assert c==[2,0]
        print(f'k={k}: {nr} rectangle laws, {nm} moments, {len(A)} equally weighted outcomes, crossing counts {c}')
    rng=Random(20261130); pairs=multi=regions=0
    for R,M,W in [(32,2,5),(48,2,6),(64,4,5),(96,4,7)]:
        h=(3*M-2)//2; S=2*h+W+4; assert R>2*S
        vals={0,1,6*R,6*R+1}
        for c in (0,R,2*R): vals.update(v for v in (c-S-1,c-S,c-S+1,c+S-1,c+S,c+S+1) if v>=0)
        for x,y in product(vals,repeat=2):
            for b in {(x,y),(-x,y),(x,-y),(-x,-y)}:
                if b!=(0,0) and not conflict((0,0),b,R,S): geometry([(0,0),b],R,h,S); pairs+=1
        for _ in range(20):
            seeds=[]
            for _ in range(180):
                v=(rng.randrange(-3*R,3*R),rng.randrange(-3*R,3*R))
                if v not in seeds and not any(conflict(v,s,R,S) for s in seeds): seeds.append(v)
            regions+=len(geometry(seeds,R,h,S)); multi+=1
    print(f'geometry: {pairs} signed threshold pairs, {multi} compatible multi-seed sets, {regions} regions; all checks PASS')
if __name__=='__main__': main()
