# Thirty milestones in generator identification

[Learning bridge](LIDAR_BRIDGE.md) · [Scientific account](../science/README.md) · [Reproduction](../verification/README.md)

The first ten milestones assemble the state, generator and experiment. The next twenty follow the two lower bounds, the construction and the price of replacing ideal derivatives with measurements. The map tracks the main argument. Detailed constants and calculations live in the linked proofs.

## Background and preliminaries

### M01 · What can the laboratory prepare twice?

Identify a setting with its joint density operator. Repeated trials estimate its response.

Starting point · [Experiment and theorem](../science/README.md) · [Lidar `III.D](LIDAR_BRIDGE.md)

### M02 · What is lost when a label is discarded?

Compare a mixture with a flagged ensemble and explain how an accessible flag changes the reference budget.

Builds on M01 · [Experiment and theorem](../science/README.md) · [Lidar `III.E](LIDAR_BRIDGE.md)

### M03 · How much of the system can one vector occupy?

Expand a bipartite vector in reference columns and recover the rank bound on its system marginal.

Builds on M01 · [Hidden coherence](../science/hidden.md) · [Lidar `IV.B](LIDAR_BRIDGE.md)

### M04 · What changes when the probe is mixed?

Combine the column spans of the components and separate support size from the number of reference entries.

Builds on M02, M03 · [Hidden coherence](../science/hidden.md) · [Lidar `III.D–E](LIDAR_BRIDGE.md)

### M05 · Why does a reference see the same channel?

Extend the map by identity and track an off-diagonal reference block by linearity.

Builds on M03 · [Experiment and theorem](../science/README.md) · [Lidar `VI.C](LIDAR_BRIDGE.md)

### M06 · What is a physical slope?

Separate the Hamiltonian, gain and loss and check trace cancellation at first order.

Builds on M05 · [Experiment and theorem](../science/README.md) · [Lidar `IX.A](LIDAR_BRIDGE.md)

### M07 · Which rank describes the noise?

Absorb rates into jumps and explain why adding a scalar to a jump changes the Hamiltonian convention.

Builds on M06 · [Experiment and theorem](../science/README.md) · [Lidar `IX.A](LIDAR_BRIDGE.md)

### M08 · How does a slope generate a path?

Exponentiate a fixed linear map and distinguish an invariant subspace from a single vanishing derivative.

Builds on M06 · [Hidden coherence](../science/hidden.md) · [Lidar `IX.B](LIDAR_BRIDGE.md)

### M09 · How large is an observable disagreement?

Compute the half trace norm for a difference supported on a qubit coherence. Relate it to a two-outcome test.

Builds on M05 · [Hidden coherence](../science/hidden.md) · [Lidar `C.1](LIDAR_BRIDGE.md)

### M10 · Which experiment has to succeed?

Combine the rank budgets and the time model. Explain the order of choosing the list, the generator and its physical rival.

Builds on M04, M07, M08, M09 · [Experiment and theorem](../science/README.md) · [Lidar `VI.C and IX.B](LIDAR_BRIDGE.md)

## Narrative and innovation

### M11 · Why can a missing level defeat observation?

Construct an invisible projector Hamiltonian and identify a superposition that detects it.

Builds on M10 · [Hidden coherence](../science/hidden.md)

### M12 · Can full support still hide a signal?

Count complex constraints on a rectangular coherence. Use adjoint closure to handle both orientations.

Builds on M05, M11 · [Hidden coherence](../science/hidden.md)

### M13 · How can one implement the hidden coherence?

Factor its singular values into jump amplitudes with a common sum of squares so all moments share the same loss.

Builds on M07, M12 · [Hidden coherence](../science/hidden.md)

### M14 · Why does the sign remain undetectable?

Compute both adjoint rates. Show that the common zero-moment space is invariant at every time.

Builds on M08, M13 · [Hidden coherence](../science/hidden.md)

### M15 · How far apart are the two devices?

Choose the leading singular pair and derive its exact superposition contrast. Check the nine-level experiment.

Builds on M09, M14 · [Hidden coherence](../science/hidden.md)

### M16 · Why examine one output vector at a time?

Pull a rank-one test back through the adjoint. Relate its expectations to the full derivative matrix.

Builds on M05, M06 · [Physical design](../science/experiment.md)

### M17 · How does positivity control the rival?

Intersect the kernel of the true gain with the complement of the test vector. Deduce an inertia bound even for a full-rank rival.

Builds on M07, M16 · [Physical design](../science/experiment.md)

### M18 · Where do the probe matrices appear?

Track the transpose and normalization in the reference blocks. Derive the repeated matrix compression from a physical mixture.

Builds on M04, M16 · [Physical design](../science/experiment.md)

### M19 · What energy does the list preserve?

Sum the Gaussian frame operators, use a net on unit vectors and apply the result to each sign of a Hermitian matrix.

Builds on M18 · [Matrix estimate](../science/frames.md)

### M20 · How many dimensions can a compression lose?

Use the Gram matrix second moment to bound the distance of the restricted array from an isometry.

Builds on M19 · [Matrix estimate](../science/frames.md)

### M21 · Why can the device be chosen after the list?

Compare concentration with the size of a net of subspaces. Use the frame operator to pass from the net to every frame.

Builds on M19, M20 · [Matrix estimate](../science/frames.md)

### M22 · Why do small eigenvalues need special care?

Integrate singular-value counts of nested sets of eigenvectors to control the weighted trace norm across multiple scales.

Builds on M21 · [Matrix estimate](../science/frames.md)

### M23 · Which isometry keeps the two signs apart?

Optimize the weighted overlap by polar decomposition. Use the squared distance to control cancellation in the compressed signed matrix.

Builds on M22 · [Matrix estimate](../science/frames.md)

### M24 · How can a rival have unrestricted rank?

Remove the negative image and group the remaining positive eigenvalues. Use each full block to bound the mass of its successor.

Builds on M17, M21, M23 · [Matrix estimate](../science/frames.md)

### M25 · What if the reference is too small?

Recover cross blocks from pairs of column groups or from scalar interference. Track the normalization of every physical state.

Builds on M18, M24 · [Physical design](../science/experiment.md)

### M26 · How many preparations does this require?

Choose width and mixture size, count the split experiments and match the two lower bounds in all regimes.

Builds on M11, M15, M25 · [Physical design](../science/experiment.md)

### M27 · How does the output test certify the generator?

Convert trace bounds into an induced Frobenius estimate. Explain why positive coefficient matrix feasibility suffices.

Builds on M17, M24, M25 · [Physical design](../science/experiment.md)

### M28 · Can one positive time replace all derivatives?

Telescope the difference of two exponentials and use the strength bound to absorb the relative remainder. Identify an alias without the bound.

Builds on M08, M27 · [Finite delay](../science/delay.md)

### M29 · How accurately must outputs be measured?

Translate a generator tolerance into state error and count repetitions of bounded observables with a joint failure budget.

Builds on M09, M28 · [Finite delay](../science/delay.md)

### M30 · When does discarded information help?

Reconstruct the fixed-rank square-root example from both bounds. Explain why longer observation cannot replace missing probes and why fewer inputs can still cost many trials.

Builds on M15, M26, M27, M29 · [Experiment and theorem](../science/README.md)
