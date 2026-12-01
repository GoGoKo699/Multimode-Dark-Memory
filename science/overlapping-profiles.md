# Sharp dark-code redundancy and overlapping profiles

[Rank law](rank-law.md) · [Scientific overview](README.md) · [Local-loss capacity](https://github.com/GoGoKo699/Loss-Limited-Dark-Memory/blob/main/science/vanishing-loss.md)

For $`N`$ two-level emitters and $`r`$ independent collective lowering profiles, the largest noiseless penalty over all supplied profiles is asymptotic to $`\tfrac r2\log_2(N/r)`$ as $`N/r\to\infty`$. Disjoint nearly equal uniform groups attain the leading coefficient. A rank-two construction with genuine overlap has a smaller dark space than every disjoint rank-two family for sufficiently large $`N`$. Its extra penalty tends to $`\log_2(2/\sqrt3)`$ qubits and persists under sufficiently small positive homogeneous local loss.

## 1. A sharp universal noiseless bound

Use the [excitation grading](rank-law.md#3-a-stationary-code), write $`P_G`$ for the projector onto the common dark space, and put $`d_G=\dim\mathcal K_G`$. For $`q<1/2`$, let $`\tau_q=\mathrm{diag}(1-q,q)`$ and $`z=q/(1-q)`$. The [weighted kernel argument](https://github.com/GoGoKo699/Loss-Limited-Dark-Memory/blob/main/science/weighted-kernel.md#1-weighted-common-kernel-theorem) gives

```math
w_G(q)=\operatorname{Tr}(P_G\tau_q^{\otimes N})\ge (1-z)^r.
```

For completeness, let $`h_k^{(a)}`$ count the $`k`$-excitation states dark to the first $`a`$ profiles. Commutation makes the next lowering operator a map from the preceding kernel in sector $`k`$ to the preceding kernel in sector $`k-1`$. Rank-nullity gives $`h_k^{(a)}\ge h_k^{(a-1)}-h_{k-1}^{(a-1)}`$, with $`h_{-1}^{(a-1)}=0`$. Multiplying by $`z^k`$ and summing shows that each added constraint retains at least a factor $`1-z`$ in the weighted count. The starting count is $`(1+z)^N`$.

Because $`P_G`$ commutes with excitation number, the conditioned density operator $`\rho=P_G\tau_q^{\otimes N}/w_G(q)`$ satisfies $`D(\rho\|\tau_q^{\otimes N})=-\log_2 w_G(q)`$. Here $`D`$ is quantum relative entropy in bits. Put $`b=N/r`$, choose $`s=(b\log_2 b)^{-1/2}`$, and set $`q=(1-s)/2`$ for sufficiently large $`b`$. Then $`1-z=2s/(1+s)`$ and

```math
D(\rho\|\tau_q^{\otimes N})
\le \frac r2\log_2 b+\frac r2\log_2\log_2 b+O(r).
```

To compare with the maximally mixed state, write $`\mu=\operatorname{Tr}(\rho\mathsf N)`$ for the mean excitation. Measuring $`\mathsf N`$ and applying relative-entropy data processing gives a bound on the mean shift. For a $`\mathrm{Bin}(N,q)`$ reference, the centered moment-generating function is at most $`\exp(Nt^2/8)`$ by the bounded-variable moment-generating-function inequality. The relative-entropy variational inequality, optimized over $`t`$, yields

```math
|\mu-Nq|\le \sqrt{\tfrac12 N(\ln 2)D(\rho\|\tau_q^{\otimes N})}.
```

Expanding the logarithms of the two product reference states gives

```math
D(\rho\|(I/2)^{\otimes N})
=D(\rho\|\tau_q^{\otimes N})+
 N D(\tau_q\|I/2)+(\mu-Nq)\log_2 z.
```

The second term is $`O(Ns^2)`$ and the magnitude of the last is $`O\bigl(s\sqrt{N r\log_2 b}\bigr)=O(r)`$. Since $`S(\rho)\le\log_2 d_G`$, this proves

```math
N-\log_2 d_G
\le \frac r2\log_2 b+\frac r2\log_2\log_2 b+O(r).
```

The [disjoint-group count](rank-law.md#a-finite-converse-construction) gives a penalty $`\frac r2\log_2 b+O(r)`$. The constants in these bounds are independent of the supplied profiles and rank, so the leading coefficient applies to all sequences with $`N/r\to\infty`$.

## 2. An exact count with overlap

Partition $`N=3m`$ emitters into three sets $`A,B,C`$ of size $`m`$, and let $`J_D^-=\sum_{i\in D}\sigma_i^-`$. Supply the two profiles

```math
L_1=J_A^-+J_C^-,
\qquad
L_2=J_B^-+J_C^-.
```

The profile matrix has rank two, with column vectors in the three distinct directions $`(1,0)`$, $`(0,1)`$ and $`(1,1)`$. An invertible change of row basis preserves the number of directions. Two rows of disjoint support could yield at most two directions, so the overlap is intrinsic to the profile span.

For each set, the [spin decomposition](rank-law.md#4-what-one-collective-mode-already-supplies) has a lowering chain of length $`\ell+1`$ for every spin $`\ell/2`$, with multiplicity $`\binom{m}{k}-\binom{m}{k-1}`$ at $`\ell=m-2k`$. On any triple of chains with parameters $`\ell_A,\ell_B,\ell_C`$, scale the chain basis so that lowering is ordinary differentiation of a polynomial in $`a,b,c`$ of individual degrees at most $`\ell_A,\ell_B,\ell_C`$. This uses only a similarity for dimension counting. The two common-kernel equations are

```math
(\partial_a+\partial_c)F=(\partial_b+\partial_c)F=0.
```

Changing coordinates to $`(a,b,a+b-c)`$ gives $`F=f(a+b-c)`$. If $`f`$ has degree $`j`$, the degree of $`F`$ in each of $`a,b,c`$ is exactly $`j`$, so the common-kernel dimension on the triple is $`\min(\ell_A,\ell_B,\ell_C)+1`$.

For each integer $`u\ge0`$, the total multiplicity of chains with $`\ell\ge u`$ in one set is $`\binom m{\lfloor(m-u)/2\rfloor}`$ by telescoping. Counting each triple once for every $`0\le u\le\min(\ell_A,\ell_B,\ell_C)`$ gives the exact dimension

```math
d_{\mathrm{over}}
=\sum_{u=0}^m\binom m{\lfloor(m-u)/2\rfloor}^{\!3}
=\sum_{k=0}^m\binom mk^{\!3}.
```

The second equality follows from binomial symmetry and parity. The last sum is the Franel number. The binomial local Gaussian limit and a Gaussian tail bound give

```math
2^{-3m}d_{\mathrm{over}}
\sim \left(\frac{2}{\pi m}\right)^{3/2}\sqrt m
       \int_{-\infty}^{\infty}e^{-6u^2}\,du
=\frac{2}{\pi\sqrt3\,m}
=\frac{2\sqrt3}{\pi N}.
```

In this calculation $`u=(k-m/2)/\sqrt m`$. Stirling's estimate gives uniform convergence on each bounded $`u`$ interval. The tails tend to zero uniformly after scaling by $`m`$: the binomial probabilities are bounded above by their central maximum $`O(m^{-1/2})`$, and the sum of their cubes outside the interval is therefore $`O(m^{-1})`$ times the binomial tail probability.

## 3. What disjoint groups can attain

Let $`c_j=2^{-j}\binom{j}{\lfloor j/2\rfloor}`$ be the dark-space fraction for one uniformly coupled group. For two disjoint groups of sizes $`j_1,j_2\ge1`$, the fraction is $`c_{j_1}c_{j_2}`$, even if some emitters are uncoupled. The bound

```math
c_j\ge \sqrt{\frac{2}{\pi(j+2)}}
```

follows from $`c_{2n-1}=c_{2n}`$ and the fact that $`c_{2n}\sqrt{n+1/2}`$ decreases to $`1/\sqrt\pi`$. The squared ratio of successive terms in that sequence is $`1-1/[4(n+1)^2]`$, and Stirling's formula gives its limit. For $`j_1+j_2\le N`$, the arithmetic–geometric mean inequality then gives $`c_{j_1}c_{j_2}\ge 4/[\pi(N+4)]`$. Two groups of nearly equal size attain $`4/(\pi N)`$ asymptotically. Together with the overlap count, this gives an extra overlap penalty of $`\log_2(2/\sqrt3)+o(1)`$ qubits against the best disjoint example at rank two.

Positive local loss does not remove the comparison when it is sufficiently small. Let $`\epsilon`$ be the probability of loss on one excited emitter, and let $`Q_{\mathrm{dark}}`$ denote the [dark-input channel capacity](https://github.com/GoGoKo699/Loss-Limited-Dark-Memory/blob/main/science/capacity.md#2-the-restricted-channel-remains-degradable). Uniformly in $`G`$, for $`0\le\epsilon\le1/2`$,

```math
0\le \log_2 d_G-Q_{\mathrm{dark}}(G,1-\epsilon)
\le 2N h_2(\epsilon).
```

For the lower bound on capacity, send the maximally mixed dark input. Each environmental qubit has excitation probability at most $`\epsilon`$. Bounding each entropy by its dephased binary entropy and using subadditivity gives $`S(E)\le Nh_2(\epsilon)`$. The joint output entropy is $`\log_2 d_G`$, so the Araki–Lieb inequality bounds coherent information below by $`\log_2 d_G-2 S(E)`$. Capacity cannot exceed the logarithm of the input dimension.

As a finite example, $`m=3`$ gives $`d_{\mathrm{over}}=56`$, while the smallest dark dimension among disjoint rank-two profiles on nine emitters is $`60`$. At $`\epsilon=10^{-4}`$ the disjoint capacities exceed the overlap capacity by at least $`\log_2(60/56)-18 h_2(10^{-4})>0.073`$ qubits. Both use the same nine-emitter independent-damping benchmark. For growing $`N`$, taking $`\epsilon=N^{-3}`$ retains the extra penalty $`\log_2(2/\sqrt3)+o(1)`$. The [sister result](https://github.com/GoGoKo699/Loss-Limited-Dark-Memory/blob/main/science/vanishing-loss.md) gives the leading worst-case penalty for the full joint size–loss limit and the exact finite capacity of one uniform group.

## 4. Attribution and scope

The [rank-one spin count](rank-law.md#4-what-one-collective-mode-already-supplies) and the [excitation-weighted kernel bound](https://github.com/GoGoKo699/Loss-Limited-Dark-Memory/blob/main/science/weighted-kernel.md) supply the counting foundations. The present page proves the leading noiseless coefficient for arbitrary growing rank and the explicit rank-two overlap count. The operational noisy crossover and one-group capacity are derived in Loss-Limited Dark Memory. See the [comparison with generic Hilbert-series results](../references/related-work.md#connection-to-squares-of-linear-forms) for a separate algebraic route to exact rank-two counts.
