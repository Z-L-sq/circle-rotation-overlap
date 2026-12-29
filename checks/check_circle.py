"""Exact checks for the alternating-quartet lower bound and the 16-cell example.
This script does not replace the integration argument for general measurable sets.
"""
from itertools import product
from fractions import Fraction as F

def alternating(p):
    return all(p[i]!=p[(i+1)%4] for i in range(4))

def monochrome(p,q):
    return sum(int(p[i]==p[(i+1)%4]==q[(i+2)%4])+
               int(q[i]==q[(i+1)%4]==p[(i+3)%4]) for i in range(4))

def main():
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    Q=list(product((0,1),repeat=4))
    mismatches=[]
    for p in Q:
        adj=sum(p[i]==p[(i+1)%4] for i in range(4))
        opp=sum(p[i]==p[(i+2)%4] for i in range(4))
        assert adj>=2*int(not alternating(p))
        assert opp>=4*int(alternating(p))
        for q in Q:
            if alternating(p)!=alternating(q):
                mismatches.append(monochrome(p,q))
    assert len(mismatches)==56 and min(mismatches)==1
    print("256 pairs of quartets checked. All 56 mixed pairs force a monochromatic triple.")
    S={0,1,2,3,4,5,7,10}
    counts=[len(S&{(i+k)%16 for i in S}) for k in range(4,9)]
    assert len(S)==8 and counts==[3,3,3,3,2]
    print("16-cell construction. Intersection counts at shifts 4 through 8:",counts)
    a,b=F(1830127,10_000_000),F(1830128,10_000_000)
    assert (1+4*a)**2<3<(1+4*b)**2
    print("Lower bound (sqrt(3)-1)/4 is between 0.1830127 and 0.1830128.")

if __name__=='__main__':main()
