# From the matrix estimate to a laboratory experiment

[Theorem](README.md) · [Matrix estimate](frames.md) · [Finite delay](delay.md)

A single input list works for every output projector. The projectors used in the proof are mathematical tests on the reconstructed joint outputs. Varying them leaves the input list unchanged.

## Why one sign has small rank

Write $`\Delta=\mathcal K-\mathcal L`$ for a rival generator minus the promised generator. For any unit system vector $`y`$ let $`P_y=|y\rangle\langle y|`$ and $`X=\Delta^*(P_y)`$, using the Hilbert–Schmidt adjoint. In the [generator convention](README.md),

```math
\mathcal L^*(P_y)=D^\dagger P_y+P_y D+
\sum_j J_j^\dagger P_y J_j .
```

The true gain is positive of rank at most $`r`$. The difference of the drifts vanishes as a quadratic form on the orthogonal complement of $`y`$. The rival gain is positive. On the intersection of that complement with the kernel of the true gain, $`X`$ is nonnegative. By the min–max principle it has at most $`k=\min(d,r+1)`$ negative eigenvalues, even for an unrestricted physical rival.

## A reference carries a matrix

Take an integer $`A`$ large enough for both size conditions of the [matrix estimate](frames.md). Choose a width $`b`$ and a number $`t`$ of mixture components.

- If $`a\ge Ak`$, set $`b=a`$ and $`t=\min(s,\lfloor a/(Ak)\rfloor)`$.
- Otherwise set $`b=Ak`$ and $`t=1`$. We implement this virtual width in pieces.

Take $`n=\lceil A d/(bt)\rceil`$ and draw the Gaussian arrays in the estimate. For each $`i`$, let the columns of $`G_{il}^\dagger`$ be $`z_{lp}`$. Form the vectors and normalization

```math
|\psi_l\rangle=\sum_{p=1}^b z_{lp}\otimes |p\rangle,\qquad
N_i=\sum_l\|\psi_l\|^2 .
```

Use the sum of their outer products divided by $`N_i`$. Its rank is at most $`t`$. One can prepare normalized components with probabilities proportional to their squared norms and discard the index. Projecting the joint derivative difference onto $`y`$ gives a reference matrix with entry $`p,q`$ equal to

```math
N_i^{-1}\sum_l z_{lq}^\dagger X z_{lp}
=N_i^{-1}F_i(X)_{qp}.
```

The transpose arises from the input block $`|z_{lp}\rangle\langle z_{lq}|`$. It preserves trace norm. Projection onto a unit vector cannot increase that norm. Put

```math
\eta=\max_j\|(\Delta\otimes\mathrm{id}_a)(\rho_j)\|_1
```

over the physical probes. When $`b=a`$ this gives $`\|F_i(X)\|_1\le N_i\eta`$. The upper frame bound gives $`\sum_i N_i\le1.01ntd`$ by taking its trace. Equal normalizations are unnecessary.

## Using fewer reference levels

When $`b\gt a`$ each array has one component. Put $`g=\lceil b/\max(1,\lfloor a/2\rfloor)\rceil`$ in this case and $`g=1`$ when $`b=a`$.

**At least two levels.** Split the columns into $`g`$ groups of size at most $`\lfloor a/2\rfloor`$. Test each group and each unordered union of two groups, normalizing each probe separately. Pad unused levels with zero. The virtual matrix equals the sum of embedded principal pair blocks minus $`g-2`$ copies of its block diagonal. The pair normalizations sum to $`(g-1)N_i`$, and single groups contribute $`N_i`$. The triangle inequality bounds the reconstructed trace norm by $`(2g-3)N_i\eta`$.

**One level.** For each column $`u`$ recover $`q(u)=u^\dagger X u`$ by preparing its normalization and restoring its squared length. For each pair $`u,v`$ also use $`u+v`$ and $`u+iv`$. Then

```math
\begin{aligned}
2u^\dagger Xv={}&q(u+v)-q(u)-q(v)\\
&-i\big(q(u+iv)-q(u)-q(v)\big).
\end{aligned}
```

Zero vectors need no preparation. Each recovered entry has magnitude at most $`3\eta(\|u\|^2+\|v\|^2)`$. Sum absolute entries to bound the trace norm by $`6gN_i\eta`$. All cases obey this last bound.

**Cost.** With $`b=a`$ the list length is $`n=O(1+d/(as)+dk/a^2)`$ by the floor bound. Otherwise it is $`O(ng^2)=O(dk/a^2)`$ since $`n=\lceil d/k\rceil`$ and $`g=O(k/a)`$ with universal constants. Also $`k\le2\min(d,r)`$. The virtual arrays are classical design data. The experiment assumes arbitrary calibrated preparations and joint tomography.

## Inverting the slopes

On the event of the matrix estimate, $`E(X)\le6.06gd\eta`$, hence $`\|X\|_1\le61gd\eta`$. For a Hermitian $`W`$ of unit Frobenius norm every unit-vector expectation of $`\Delta(W)`$ has magnitude at most $`61gd\eta`$ by duality. Its Frobenius norm is at most $`\sqrt d`$ times this bound. The squared Frobenius norms of the two Hermitian parts of an arbitrary input add to its squared norm, and likewise for their images. In induced Frobenius norm,

```math
\|\Delta\|_{2\to2}\le L\eta,\qquad L=61g d^{3/2}.
```

This proves uniqueness. To reconstruct, fix a traceless Hilbert–Schmidt orthonormal basis $`T_u`$ for the traceless matrices. Parameterize the gain by $`\sum_{uv}C_{uv}T_u W T_v^\dagger`$, and use the corresponding loss with $`\sum_{uv}C_{uv}T_v^\dagger T_u`$. Fit a trace-zero Hermitian Hamiltonian and a positive semidefinite $`C`$ to the joint slopes. Factoring $`C`$ gives jumps, so this linear semidefinite feasibility problem covers every physical candidate. For slopes within trace norm error $`\epsilon`$, any physical fit within that tolerance has generator error at most $`2L\epsilon`$. Individual jump coordinates need not be stable.

The [finite-delay argument](delay.md) converts the same design into an experiment using only ordinary outputs.
