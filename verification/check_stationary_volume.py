from math import comb
from collections import Counter
for m in range(2,51):
    c=[comb(m,j)-(comb(m,j-1) if j else 0) for j in range(m//2+1)]
    assert sum(c)==comb(m,m//2) and max(c)*m**.5<3*sum(c)
    cc=Counter()
    for j,x in enumerate(c):
        for k,y in enumerate(c): cc[j+k]+=x*y
    assert max(cc.values())<=max(c)*sum(c)
print('Block multiplicities and stationary peaks OK')
