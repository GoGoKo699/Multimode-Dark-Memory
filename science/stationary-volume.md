# What does a fixed excitation number cost?

Keep the [vacuum model](model.md) with 1 ≤ r = o(N). Let M be the minimum over profiles of the largest common kernel dimension in any one charge sector. Then

    N − log₂ M = ((r+1)/2) log₂(N/r) + O(r).

At fixed r the extra half logarithm changes the polynomial number of basis states that fit. The [all-sector law](rank-law.md) alone does not locate them in charge.

## A downward-closed basis

Choose an ordered homogeneous basis b of the kernel. For Rᵢ = Lᵢ† the vectors R^α b span the full system by induction, since the orthogonal complement of the kernel in sector k is the sum of ranges Rᵢ Hₖ₋₁. List the vectors by total monomial degree, then lexicographic exponent and then basis index. Keep each vector that increases the span. For fixed b the retained exponents form a down-set. A dependence on earlier entries persists after multiplication by any Rᵢ because the operators commute and the order respects addition.

Exactly 2^N entries survive, with binomial multiplicities in final charge k. Put D = ceil √(8N(r+3) ln 2). Each tail beyond N/2 ± D/4 contains at most 2^N exp(−D²/(8N)) entries by Hoeffding's inequality. Central entries of degree at least D map to the lower tail by replacing each exponent with its integer half and keeping b. Their charge drops by at least D/2. Each image remains retained with at most 2^r preimages. Counting tails inclusively leaves more than half the entries central and of degree below D.

Their generators have charge in [N/2−5D/4,N/2+D/4]. Each generator accounts for at most binom(D+r−1,r) entries. Hence

    2^(N−1) ≤ (2D+2) M binom(D+r−1,r).

Use binom(D+r−1,r) ≤ [e(D+r)/r]^r and log₂ D = log₂(N/r)/2 + log₂ r + O(1). Computing all sector kernels and encoding into the largest suffices, with no polynomial runtime claim.

## Balanced blocks force the extra loss

Use the [disjoint blocks](rank-law.md) of sizes m equal to floor or ceiling of N/r. A block has binom(m,j) − binom(m,j−1) states at charge j ≤ m/2. Divide by the sum, the central binomial coefficient. The peak is O(1/√m). Indeed for l=floor(m/2)−j the binomial ratio to the center is at most exp(−l²/(m+1)) by multiplying consecutive ratios, and the difference factor (m−2j+1)/(m−j+1) is O((l+1)/m). Convolution cannot increase that peak. Multiply by the block totals, each at most C 2^m/√m, to obtain the opposite bound. For one homogeneous profile this separates order 2^N/N stationary states from order 2^N/√N dark states. For growing r the O(r) term can obscure the additional half logarithm.

[Run the finite check](../verification/check_stationary_volume.py) · [Project home](../README.md)
