# From dark-space dimension to quantum capacity

[Learning route](README.md) · [Milestones](milestones.md) · [Scientific account](../science/README.md)

The selected educational anchor is **Mark M. Wilde, _From Classical to Quantum Shannon Theory_, arXiv:1106.1445v8, 14 July 2019**. Use the [version record](https://arxiv.org/abs/1106.1445v8) and [versioned PDF](https://arxiv.org/pdf/1106.1445v8). Wilde supplies the entropy and channel-coding foundations for comparing dark-space dimension with quantum capacity. Daniel A. Lidar’s [decoherence-free-subspace review](https://arxiv.org/abs/1208.5791v3) supplies supporting physical background.

## 1. Begin with a stored qubit

Read the [four-emitter example](../science/examples.md#1-encode-an-arbitrary-qubit). Its two profiles are the rows of

```math
G=\begin{pmatrix}1&1&1&1\\1&2&3&4\end{pmatrix}.
```

In the one-excitation sector, an amplitude vector $`u=(u_1,u_2,u_3,u_4)`$ is dark when

```math
u_1+u_2+u_3+u_4=0,
\qquad
u_1+2u_2+3u_3+4u_4=0.
```

The example gives two orthonormal solutions, so both constraints vanish on every encoded superposition. The stored object is an unknown qubit, including its correlations with a reference. The next question is why this cancellation protects it in the full emitter–reservoir dynamics. Lidar’s account of protected subspaces is the starting point for that explanation.

## 2. Exact reading locations in the anchor

| Wilde v8 location | Foundation to take forward | Application here |
|---|---|---|
| §11.5, especially Theorem 11.5.1 | Coherent information measures the receiver’s entropy advantage over the environment. The logarithm of a Hilbert-space dimension bounds available entropy. | A noiseless dark input of dimension $`d`$ carries $`\log_2 d`$ qubits per cell asymptotically. An environment with residual local loss requires a different capacity calculation. |
| §11.8, Theorems 11.8.1–11.8.2 and Exercise 11.8.7 | Relative entropy decreases under a channel and is additive on product references. | Measure total excitation, control its mean under the tilted state, then compare the tilted product with the maximally mixed state in the [sharp rank proof](../science/overlapping-profiles.md#1-a-sharp-universal-noiseless-bound). |
| §§13.5.1–13.5.2, especially Theorem 13.5.2 and Exercise 13.5.4 | Degradability gives concavity of input coherent information and additivity after optimization. | It allows symmetry averaging for one uniform group and adds capacities across disjoint groups in the [sister derivation](https://github.com/GoGoKo699/Loss-Limited-Dark-Memory/blob/main/science/vanishing-loss.md). |
| §24.7.2, Proposition 24.7.2 | Amplitude damping has an exact one-variable quantum-capacity formula. | Wilde’s damping probability $`\gamma`$ is the sister project’s local loss $`\epsilon=1-\eta`$. Its benchmark is $`NQ_{\mathrm{AD}}(\eta)`$ for $`N`$ independent emitters. |

### Supporting reading in Lidar

For the physical mechanism, use Lidar [arXiv:1208.5791v3](https://arxiv.org/abs/1208.5791v3), 24 October 2013. Page numbers below count the PDF’s first page as page 1.

| Review location | Foundation to take forward | Translation needed here |
|---|---|---|
| II.B, PDF pp. 2–3, Eqs. (4)–(10) | Collective dephasing gives a common phase within a fixed-weight subspace; rate is logarithmic code dimension divided by physical-qubit count. | Our noise is collective lowering. A fixed excitation sector removes free-precession phases, but its darkness requires additional linear constraints. |
| II.C, PDF p. 3, Eqs. (11)–(14) | Kraus operators restricted to a protected subspace share one unitary action, up to scalar factors. | The repository proves the reduced channel's action by first treating the complete vacuum Hamiltonian. |
| II.D, PDF pp. 4–5, Eqs. (19)–(21), Hamiltonian Theorem 1 | Common interaction-operator eigenvalues and a system Hamiltonian that preserves the subspace yield unitary reduced evolution. | The present microscopic protection uses a specified vacuum bath state; its raising and lowering operators need not satisfy that bath-independent criterion. |
| IV.E, PDF p. 15, Eqs. (86)–(90) | High-rate encoding already exists for the review's collective-decoherence DFS. | That example counts spin-singlet states under collective SU(2) noise. It is not the lowering-only dark-space count. |
| V.A, beginning on PDF p. 16; Theorem 2 and Eqs. (99)–(100) on p. 17 | An adjoint-closed unital noise algebra decomposes into noiseless and gauge factors. | The repository bounds common-kernel subspace codes. Its commuting lowering algebra is not adjoint-closed, and its theorem does not optimize all noiseless subsystems. |

The review labels a result “Theorem 1” in both II.C and II.D. The section and equation numbers above identify which statement is intended.

## 3. Translate the notation and assumptions

| Review notation | Project notation and meaning |
|---|---|
| System $`S`$ and bath $`B`$ | The $`N`$ emitters and the bosonic reservoir. |
| Good subspace $`\mathcal H_G`$ | A selected code inside $`\mathcal K_G=\bigcap_a\ker L_a`$. |
| Interaction $`\sum_\alpha S_\alpha\otimes B_\alpha`$ | Rotating-wave terms containing both $`L_a`$ and $`L_a^\dagger`$, paired with reservoir creation and annihilation operators. |
| System Hamiltonian $`H_S`$ | $`H_A=\omega\mathsf N`$ and any explicitly allowed code-preserving addition. |
| Code dimension $`d_N`$ and rate $`r_N`$ | $`d=\dim\mathcal K_G`$ gives $`q=\lfloor\log_2d\rfloor`$ whole logical qubits and rate $`q/N`$. In this project $`r`$ instead denotes profile rank. |

The decisive physical step is checked on the joint emitter–bath space. For $`|\psi\rangle\in\mathcal K_G`$,

```math
a_\lambda^\dagger L_a
\bigl(|\psi\rangle\otimes|\mathrm{vac}\rangle\bigr)=0,
\qquad
L_a^\dagger a_\lambda
\bigl(|\psi\rangle\otimes|\mathrm{vac}\rangle\bigr)=0.
```

The first term vanishes on the code; the second vanishes on the vacuum. There is no requirement that $`L_a^\dagger|\psi\rangle=0`$. Consequently applying Lidar’s bath-independent criterion would require checking the raising terms on the emitter code as well.

The [storage model](../science/model.md#3-exact-vacuum-invariance) also requires vacuum-preserving reservoir dynamics and a system Hamiltonian that preserves the code. The identity $`[\mathsf N,L_a]=-L_a`$ ensures that $`\omega\mathsf N`$ preserves the common kernel. A general code undergoes known free precession, which recovery can reverse. A [fixed-excitation subcode](../science/rank-law.md#3-a-stationary-code) acquires only a global phase and admits one decoder for every storage duration. Thermal occupation, an incompatible Hamiltonian, or a new spatial profile requires additional analysis.

## 4. The steps supplied by this project

**Simultaneous constraints at arbitrary profile rank.** Single-excitation cancellation explains the opening example. The many-excitation theorem must account for spin saturation and the compatibility of several constraints. The lowering operators commute, and any product of total degree greater than $`N`$ vanishes. The [rank-law proof](../science/rank-law.md#1-a-finite-common-kernel-theorem) uses these two facts to construct the injective map

```math
|\psi\rangle\longmapsto
\bigl(P_G L^\alpha|\psi\rangle\bigr)_{|\alpha|\le N}.
```

For every nonzero input, a nonzero lowering monomial of maximal degree lands in the common kernel and survives $`P_G`$. Counting its possible multi-indices yields

```math
\dim\mathcal K_G\ge
\left\lceil\frac{2^N}{\binom{N+r}{r}}\right\rceil.
```

This applies a standard finite nilpotent-module dimension argument. The supplied profiles need no permutation symmetry. The [algebraic attribution](../references/related-work.md#what-is-inherited) explains that foundation.

**Convert dimension into a resource law.** Taking logarithms gives $`N-o(N)`$ logical qubits for every $`r=o(N)`$. The [weighted count and change of reference](../science/overlapping-profiles.md#1-a-sharp-universal-noiseless-bound) show why the sharp leading penalty is $`\tfrac r2\log_2(N/r)`$. The disjoint-group example attains this coefficient using the inherited one-mode count. The explicit [rank-two overlap](../science/overlapping-profiles.md#2-an-exact-count-with-overlap) further reduces the common kernel. Its exact dimension follows from simultaneous differentiation on three spin chains.

**Follow the count into a lossy channel.** For homogeneous local amplitude damping, the common kernel is preserved and collective loss vanishes on it. Use Wilde §24.7.2 for the independent-loss benchmark. [Loss-Limited Dark Memory](https://github.com/GoGoKo699/Loss-Limited-Dark-Memory/blob/main/science/vanishing-loss.md) then determines the exact one-group capacity and the joint size–loss crossover. The overlap comparison near zero loss remains subleading in that asymptotic law.

**Pay for encoding and decoding.** A large subspace does not automatically give an efficient encoder. The [endpoint construction](../science/encoding-and-precision.md) computes exact rational kernels in logarithmic-size blocks, chooses fixed-excitation sectors and compiles block unitaries. It achieves rate one with polynomial endpoint cost for $`r=o(\log N)`$, including fixed rank, under its declared coefficient and gate model. General $`r=o(N)`$ retains the existence theorem. Standard gate synthesis is inherited. Endpoint approximation and a wrong physical coupling matrix have separate error bounds.

## 5. Foundations, proofs and dependencies

| Role | Authoritative route |
|---|---|
| Selected educational foundation | Wilde v8, §§11.5, 11.8, 13.5 and 24.7.2. |
| Supporting protected-subspace physics | Lidar v3, the sections and equations listed above. |
| Physical assumptions and reference-sensitive storage guarantee | [Model](../science/model.md). |
| Local counting proof, stationary-sector cost and redundancy law | [Rank law](../science/rank-law.md) and [sharp coefficient and overlap](../science/overlapping-profiles.md). |
| Finite-input algorithm, circuit cost and precision accounting | [Encoding and precision](../science/encoding-and-precision.md). |
| Earlier rank-one counts, multimode comparisons, local-algebra ingredients and synthesis sources | [Related work](../references/related-work.md), [source register](../references/source-register.md) and [bibliography](../references/bibliography.bib). |
| Bounded computational evidence | [Verification](../verification/README.md); finite calculations complement the analytical proofs. |

Wilde’s entropy and channel theorems give the language for comparing noiseless redundancy with information lost under local damping. The local proofs establish the size of the common kernel and the costs of the stated boundary encoding.
