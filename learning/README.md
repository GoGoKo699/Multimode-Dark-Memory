# Learning the dark-memory argument

[Repository overview](../README.md) · [Scientific account](../science/README.md) · [30-milestone map](milestones.md) · [Source bridge](anchor-and-bridge.md)

Start with the [four-emitter stored qubit](../science/examples.md). Two different radiation patterns impose two amplitude-sum constraints. The displayed orthonormal codewords satisfy both, so every unknown superposition is dark. This gives a concrete object to keep in view while studying the general model and dimension theorem.

The selected educational anchor is **Mark M. Wilde, _From Classical to Quantum Shannon Theory_, arXiv:1106.1445v8, 14 July 2019**. Use the [versioned PDF](https://arxiv.org/pdf/1106.1445v8) with the [source bridge](anchor-and-bridge.md) to connect logarithmic dimension, relative entropy and capacity. Daniel A. Lidar’s [review](https://arxiv.org/abs/1208.5791v3) provides supporting background on protected-subspace physics.

## An example-first reading route

1. **See the stored information.** Read [Examples, Sections 1–2](../science/examples.md#1-encode-an-arbitrary-qubit). Follow the cancellation of both profiles and the common phase of the one-excitation codewords.
2. **Understand protection.** Read Lidar II.B–D alongside [the supporting reading](anchor-and-bridge.md#supporting-reading-in-lidar), then [the storage model](../science/model.md). Identify the roles of emitter-side darkness, reservoir vacuum and Hamiltonian invariance.
3. **Count the available codewords.** Read [the nilpotent injection proof](../science/rank-law.md#1-a-finite-common-kernel-theorem) and the stationary-sector corollary. Use Wilde §§11.5 and 11.8 with the [weighted rank proof and overlap example](../science/overlapping-profiles.md) to derive the sharp coefficient and see where disjoint groups cease to be extremal.
4. **Account for implementation.** Read [encoding and precision](../science/encoding-and-precision.md), then [the verification guide](../verification/README.md). Distinguish a supplied exact coefficient matrix, synthesis accuracy and experimental calibration.
5. **Compare the lossy channel.** Read Wilde §§13.5 and 24.7.2 alongside the [sister capacity theorem](https://github.com/GoGoKo699/Loss-Limited-Dark-Memory/blob/main/science/vanishing-loss.md). The benchmark is independent amplitude damping on the same emitter budget. [Limitations](../science/limitations.md) and [related work](../references/related-work.md) identify the physical and coding boundaries.

## The milestone map

The [30 milestones](milestones.md) organize the full route through the physical setup, linear-algebra mechanism, asymptotic resource law, endpoint construction and evidence limits. Each milestone's scientific references and dependencies connect back to the authoritative topic pages. The [source bridge](anchor-and-bridge.md#5-foundations-proofs-and-dependencies) distinguishes anchor foundations, local proofs and inherited research ingredients.

The central distinction throughout is between a general DFS criterion and a quantitative code-size guarantee. Initial vacuum and the supplied spatial span make the physical memory possible; commuting nilpotent constraints give the profile-dependent dimension bound. Polynomial endpoint compilation has its own exact-input and rank assumptions.

## Which modes survive absorption as well as emission?

Contrast four equal couplings with four distinct positive coupling strengths. Why does adding the adjoint change the answer?

[Starting result](../science/model.md) · [Solution](../science/two-sided-darkness.md) · [Finite example](../verification/check_two_sided_darkness.py)
