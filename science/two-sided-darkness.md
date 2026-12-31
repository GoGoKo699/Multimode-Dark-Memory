# Which modes survive absorption as well as emission?

[Overview](../README.md) · [Starting result](model.md) · [Finite check](../verification/check_two_sided_darkness.py)

## A stronger storage requirement

Suppose the field may initially contain excitations. Demand a subspace annihilated by every supplied collective lowering operator Lₐ **and** its adjoint. This removes both terms of the interaction on every bath vector in their domain. A common emitter frequency leaves the space invariant, with free evolution on uncoupled sites. This sufficient decoupling requirement is stronger than the [vacuum model](model.md). It does not optimize noiseless subsystems, approximate memories or active correction.

Write gⱼ for column j of G and z for the number of zero columns. Group nonzero columns when they differ only by multiplication by a unit complex scalar. If any class size is odd the simultaneous kernel is zero. Otherwise its dimension is

```math
2^z\prod_C\frac{\binom{2m_C}{m_C}}{m_C+1},\qquad |C|=2m_C.
```

All classes can be found from the outer products gⱼ gⱼ†. Row basis changes preserve the test. A single uniform mode leaves 2^N times a factor of order N^(−3/2) on even N. Distinct nonzero magnitudes for a single mode already destroy the entire simultaneous kernel. The number of field modes alone therefore gives no positive guarantee.

## Isolating each class

Let V be the common kernel. Commutators and linear combinations of operators annihilating V also annihilate V. For a lowering profile f write L(f)=Σ fⱼ σⱼ⁻. The commutator of Lₐ and Lᵦ† is a diagonal spin sum with coefficients Gₐⱼ conjugate(Gᵦⱼ). Commuting that sum with L(f) gives, up to a nonzero constant, a lowering profile multiplied pointwise by those coefficients. Iteration from a supplied row realizes its product with every polynomial in the entries of the outer products. Adjoints of the resulting operators also annihilate V, since the starting set is closed under adjoints.

For a selected class choose a row nonzero there. For each different class choose an outer-product entry separating it from the selected one. Subtract that entry's value at the other class and divide by the difference of its values. Multiplying the resulting factors gives a polynomial equal to one on the selected class and zero on the others. Thus the common kernel is killed by the isolated weighted lowering sum and its adjoint for each class. Independent rotations about Z absorb the site phases, leaving ordinary collective spin ladders. Conversely these class sums reconstruct all the original operators.

## Counting the surviving states

In each class both ladders vanish exactly on spin zero. Odd size excludes it. At size 2m subtract the multiplicity of magnetic weight one from that of weight zero, since each integer spin above zero contributes once to each. This gives binom(2m,m)−binom(2m,m−1), the stated Catalan number. The class constraints act on disjoint tensor factors. The zero columns are free. For the usual collective singlet construction see the [decoherence-free subspace review](https://arxiv.org/abs/quant-ph/0301032). Here the separating polynomials specify exactly which collective constraints an arbitrary complex profile matrix generates.
