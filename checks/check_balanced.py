"""Integer verification of the balanced-circle theorem, including equality.
Python 3.10 or later. Uses only the standard library. Run without -O.
The analytic reduction and the last integration are in Circle-overlap.pdf.
"""
from itertools import product

MASK = 65535
def shift(p,k=1):
    """Bit i in the result is bit i+k of p; subscripts modulo 16."""
    return ((p>>k)|(p<<(16-k))) & MASK

def dist(p,q,k):
    return (p^shift(q,k)).bit_count()

def self_features(p):
    return tuple((dist(p,p,k)-10)//2 for k in range(4,9))

def cross_features(p,q):
    return tuple((dist(p,q,k)+dist(q,p,k+1)-20)//2 for k in range(4,7))

# Keys are (a4,a7), values are (w4,w5,w6,w7).
TABLE = {
    (-1,-4):(0,0,0,1), (-1,-2):(0,1,0,1), (-1,0):(2,3,0,0), (-1,2):(2,0,0,0),
    (0,-3):(0,0,0,1), (0,-2):(0,1,1,1), (0,-1):(0,2,0,0), (0,0):(2,0,2,0), (0,1):(1,1,0,0),
    (1,-3):(0,1,0,1), (1,-2):(1,1,1,1), (1,-1):(2,1,2,1), (1,0):(0,1,0,0), (1,1):(0,0,0,0),
    (2,-3):(1,1,1,2), (2,-1):(0,0,0,2), (2,1):(0,0,0,0),
    (3,-3):(0,0,0,2), (3,1):(0,0,0,0)
}

def orbit(p):
    return {shift(p,k)^mask for k in range(16) for mask in (0,MASK)}

def main():
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    words=[p for p in range(65536) if all((p&(0x1111<<k)).bit_count()==2 for k in range(4))]
    assert len(words)==6**4
    reps=[p for p in words if p==min(orbit(p))]
    assert len(reps)==50
    assert len(TABLE)==19 and min(min(v) for v in TABLE.values())>=0
    A={p:self_features(p) for p in words}
    assert set(TABLE)=={(A[p][0],A[p][3]) for p in words}
    W={p:TABLE[A[p][0],A[p][3]] for p in words}
    def score(p,q):
        i,j,k=cross_features(p,q)
        return 4*i+2*j+2*k+sum(l*r for l,r in zip(W[p],A[q]))+sum(l*r for l,r in zip(W[q],A[p]))
    worst=max(score(p,q) for p,q in product(reps,words))
    assert worst==0
    print(len(reps)*len(words),"representative pairs verified. Maximum balanced score:",worst)
    tight=[p for p in reps if score(p,p)==0]
    assert tight==[255,735,1005,1695,1755]
    print("Tight diagonal representatives:",tight)
    assert all(A[p][1]>=0 and (A[p][1]==0 or W[p][1]>0) for p in tight)
    zero5=[p for p in tight if A[p][1]==0]
    assert zero5==[255,735,1005] and all(A[p][0]<=0 for p in zero5)
    assert [p for p in zero5 if A[p][0]==0]==[735,1005]
    p0,q0=735,33375
    assert min(orbit(q0))==1005
    F=orbit(p0)|orbit(q0)
    assert len(F)==64
    blocks=[{shift(p0,k)^m,shift(q0,k)^m} for k in range(16) for m in (0,MASK)]
    assert set.union(*blocks)==F and sum(map(len,blocks))==len(F)
    assert all(len({shift(p,k) for k in range(16)})==16 for p in F)
    assert all(A[p]==(0,0,0,0,1) for p in F)
    for block in blocks:
        next_block={shift(p) for p in block}
        for p in block:
            tight_q=[q for q in F if score(p,q)==0]
            assert all(cross_features(p,q)[0]>=0 for q in tight_q)
            assert {q for q in tight_q if cross_features(p,q)[0]==0}==block|next_block
    print("All 64 residual words checked. The 32 blocks allow only stay or advance.")
    for p,q,expect in [(p0,p0,(0,0,0,0,2)),(q0,q0,(0,0,0,0,2)),
                        (p0,q0,(2,2,0,2,0)),(q0,p0,(-2,-2,0,-2,0))]:
        assert tuple(dist(p,q,k)-10 for k in range(4,9))==expect
    print("Four distance rows verified. Balanced minimum = 3/16.")
    for n in range(1,11):
        # Separate sanity check for every binary selector on a short grid.
        for z in product((0,1),repeat=n):
            size=16*n
            bits=sum((((p0,q0)[z[j]]>>i)&1)<<(n*i+j) for i,j in product(range(16),range(n)))
            max_count=max((bits&((bits>>k)|(bits<<(size-k)))).bit_count()
                          for k in range(4*n,8*n+1))
            assert (max_count==3*n)==(z==z[::-1])
    print("2,046 discrete selectors checked against the symmetry characterization.")

if __name__=='__main__':
    main()
