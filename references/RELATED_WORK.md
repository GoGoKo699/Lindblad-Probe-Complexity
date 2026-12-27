# Which resource does a preparation save?

[Theorem and model](../science/README.md) · [Bibliography](references.bib)

## Identification with positivity

[Parvaiz, Aspman, Wodecki, Korpas and Mareček](https://arxiv.org/abs/2501.05270v6) connect open-system identification with linear and bilinear system theory. Reachability and observability conditions help decide when time series identify a particular system. Here one preselected list must handle every allowed autonomous generator. A hidden eigenmode can defeat an otherwise informative collection of trajectories.

[Parvaiz, Wodecki, Korpas and Mareček](https://arxiv.org/abs/2612.00808v3), Section V B and Figure 7, test pure random preparations and full initial rates on a relaxing and dephasing ladder. They report recovery with four to eight preparations for dimensions two through six when positivity is imposed. Those finite trials motivate the question of scaling. Even on that ladder, if the Hamiltonian is unrestricted, fewer than one pure system probe per dimension leave an invisible Hamiltonian perturbation at the level of initial rates. This follows by adding a projector outside the probe span. It says nothing about such a perturbation remaining invisible after the original dynamics move that span. The [all-time construction](../science/hidden.md) uses a different pair to obtain the uniform lower bound.

## A pivot can make a specific device easier

[Lang and Lu](https://arxiv.org/abs/2501.14080v1), Sections 3.3–3.5, recover one block row using $`3d-2`$ input states. Their completion step assumes the pivot block reaches the rank of the reshaped map. Their rank counts the reshaped superoperator, which includes drift terms in the generator case. They also study randomized scalar measurements and numerical optimization. The [matrix estimate](../science/frames.md) avoids a pivot promise and allows rivals with any number of jumps. With no reference the worst-case preparation cost can grow quadratically when the dissipative rank grows with dimension.

[Caiaffa and Piani](https://arxiv.org/abs/1808.10835) study channel reconstruction with a given correlated probe and local preprocessing. Operator Schmidt rank governs how many input directions a probe can test. Here the laboratory designs each joint state under a rank cap, and positivity restricts the differences it must detect. The lower bound needs a physical pair that stays indistinguishable under repeated evolution, beyond counting the entries of each reference block.

## Matrix recovery and statistical costs

[Baldwin, Deutsch and Kalev](https://arxiv.org/abs/1605.02109) distinguish uniqueness against all physical states from uniqueness restricted to low rank. [Kueng, Rauhut and Terstiege](https://arxiv.org/abs/1410.6913) give uniform low-rank matrix recovery from random rank-one tests. The ingredient used here is a related one-sided constraint. Each pulled-back difference has few negative eigenvalues even if the positive part has full rank. The proof handles correlated matrix entries produced by a **single mixed preparation**, including the scaling with its rank. The concentration input is the Gaussian Lipschitz inequality in [Rinaldo, Lecture 5, Theorem 5.1](https://stat.cmu.edu/~arinaldo/Teaching/36755/F17/Scribed_Lectures/F17_0918.pdf). The repetition estimate uses [Hoeffding's bounded-variable inequality](https://doi.org/10.1080/01621459.1963.10500830).

[Kliesch and coauthors](https://arxiv.org/abs/1701.03135) analyze low Kraus rank channel measurements. [Chen and Yu](https://arxiv.org/abs/2607.28610v2) study coefficient estimation and evolution cost under a dynamical strength bound. A full output trajectory or derivative in the present [experiment](../science/experiment.md) can require many scalar observations. The preparation theorem does not establish a better statistical complexity than these procedures.

## Related experiments

[Coherent Block Process Tomography](https://github.com/GoGoKo699/Coherent-Block-Process-Tomography/blob/e7a7c2ce6d1ec8e87713b142119cd0acdd578510/science/model.md) counts calls at a prescribed coherent block size. [Noise-Limited Hamiltonian Learning](https://github.com/GoGoKo699/Noise-Limited-Hamiltonian-Learning/blob/3798ee6e89e78e743a9b3125d14994ae94da7576/science/model.md) allows endpoint calibration uncertainty. [Quantum Detailed Balance Readout](https://github.com/GoGoKo699/Quantum-Detailed-Balance-Readout/blob/b8bf357b9ead3f5699ee1654c2dc44cf3a33b9a4/science/alias.md) shows how matched-basis population measurements can miss a derivation at a single delay. Full joint tomography removes that particular measurement restriction. The limits here persist because the preparation list itself can miss an invariant coherence.

These comparisons concern the stated models and versions. They leave adaptive input design, optimal repetition rates and efficient implementation of the measurements open.
