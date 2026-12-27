# From an open system to a probe design

[Milestones](MILESTONES.md) · [Theorem](../science/README.md)

Use Daniel A. Lidar, [*Lecture Notes on the Theory of Open Quantum Systems*, version 2](https://arxiv.org/abs/1902.00967v2), 2020. Section and equation numbers below refer to that version. The [full text](https://arxiv.org/pdf/1902.00967) develops the physical language of the experiment.

## Which register survives?

Sections III.D–E and IV.B, especially equation (95), distinguish an ensemble, its density operator and a reduced state. In this experiment the system evolves, the reference stays accessible and the mixing label disappears. A purification can be a useful mathematical description even though the laboratory cannot measure its purifying register.

For a two-level reference, one pure preparation has two system columns. Its four observed blocks act on a space spanned by at most those two columns. Mix a second such preparation on a disjoint two-dimensional system subspace and forget the label. The same four blocks can now involve all four levels. This is the support mechanism behind the [lower bound](../science/hidden.md). More support alone does not guarantee that a particular coherence is visible.

## What does a generator predict?

Read Sections V.A–B and VI.C for the Kraus representation and complete positivity. Extending a channel by the identity on an untouched system explains why the reference blocks evolve under the same linear map even when individual blocks are not density operators.

Sections IX.A–B give the generator and the semigroup, equations (266) and (268). Set the reduced Planck constant to one and absorb each rate into its jump, $`J_j=\sqrt{\gamma_j}L_j`$. A jump maps a state into the gain term. The two loss terms keep its trace unchanged. The derivative is a linear map on the initial state. Its exponential gives the finite-time channel. The rank bound applies to the generator's dissipative part and need not equal the channel's Kraus rank.

Appendix C.1, equation (C5), uses half the trace norm for state distance. The output discrepancy in the [delay estimate](../science/delay.md) uses the full trace norm. This accounts for the factor two when translating accuracy targets.

## Where the new argument begins

Turn the prediction around. Given output derivatives, which generators can explain them? A positive output projector may pull back through a generator to an indefinite matrix. The [adjoint calculation](../science/experiment.md) bounds how many negative directions remain after subtracting the true model from a physical rival. This lets us design the probes before knowing the projector or the device.

Read the [matrix proof](../science/frames.md) in two passes. First follow the signs and the projection that removes the negative part. Then check why Gaussian concentration on each small subspace, followed by weighted polar decomposition, gives a simultaneous bound. These steps supply the quantitative link from physical positivity to stable identification.
