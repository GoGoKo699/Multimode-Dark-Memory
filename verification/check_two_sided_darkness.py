import numpy as np
from functools import reduce
I=np.eye(2)
sm=np.array([[0,1],[0,0]])
def dark(G):
    n=len(G[0])
    ops=[reduce(np.kron,[sm if j==k else I for j in range(n)]) for k in range(n)]
    L=[sum(c*a for c,a in zip(row,ops)) for row in G]
    return 2**n-np.linalg.matrix_rank(np.vstack(L+[m.conj().T for m in L]))
for G,v in [([[1]*4],2),([[1,2,3,4]],0),([[1,1j,2,-2]],1),
            ([[1,1,1,1,0],[1,1,-1,-1,0]],2)]:
    assert dark(G)==v
print("Simultaneous nullities: 2 0 1 2")
