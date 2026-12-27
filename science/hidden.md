# A coherence that waiting cannot reveal

[Theorem](README.md) · [Upper bound](frames.md) · [Finite checks](../verification/README.md)

Let the input list be fixed. Write each density matrix in reference blocks $`X_{i,pq}`$, operators on the system. The collection is closed under adjoints. A signal missing from every block might ordinarily appear later through coupling to other observables. We design a pair of generators for which its evolution is autonomous.

## Unused support

A joint state of rank at most $`s`$ has system marginal rank at most $`as`$, by expanding each eigenvector in the reference basis. If $`mas\lt d`$, a unit vector orthogonal to all these supports exists. A Hamiltonian proportional to its projector leaves every preparation unchanged. The zero generator does too. A superposition with an orthogonal vector distinguishes their actions.

## An invisible moment even with full support

Split the space into orthogonal summands $`U,V`$ of dimensions $`k=\min(r,\lfloor d/2\rfloor)`$ and $`d-k`$. If

```math
m a^2 \lt k(d-k),
```

there is a nonzero map $`B:U\to V`$, extended by zero on $`V`$, such that $`\mathrm{Tr}(B X_{i,pq})=0`$ for every block. These are at most $`ma^2`$ complex linear equations. The adjoint moment vanishes too. Write a normalized singular value decomposition

```math
B=\sum_{j=1}^{l} h_j |w_j\rangle\langle v_j|,\quad
1=h_1\ge\cdots\ge h_l\gt 0,
```

where the frames belong to $`V`$ and $`U`$ respectively and $`l\le k`$. Choose positive coefficients with $`\alpha_j\beta_j=h_j`$ and $`\alpha_j^2+\beta_j^2=2`$. For example take $`\alpha_j^2=1+\sqrt{1-h_j^2}`$. Use the two lists of jumps

```math
J_j^\pm=\alpha_j|v_1\rangle\langle v_j|
          \ \pm\ \beta_j|w_1\rangle\langle w_j| .
```

Use zero Hamiltonian in this representation. Centering the jumps if desired does not increase their number. The common loss operator $`S=\sum_j(J_j^\pm)^\dagger J_j^\pm`$ is diagonal in those frames with entries $`\alpha_j^2,\beta_j^2`$. Consequently $`SB+BS=2B`$.

For an arbitrary block $`X`$, put $`u=\mathrm{Tr}(BX)`$ and $`v=\mathrm{Tr}(B^\dagger X)`$. The only sign-dependent part of the gain is

```math
\pm\big(u |v_1\rangle\langle w_1|+
v |w_1\rangle\langle v_1|\big).
```

Taking the two moments of the gain gives $`\pm(u,v)`$ because $`h_1=1`$. The anticommutator contributes $`-(u,v)`$. Hence both moments are constant for the plus sign and decay at rate two for the minus sign. On their joint kernel the generators coincide and leave the kernel invariant. Exponentiation therefore gives identical outputs for **every** input block at **every** time. Matching slopes by itself would not imply this conclusion.

## A distinguishing input

On the span of $`v_1,w_1`$ only the first jump acts, as the identity or a phase flip. Start from their equal positive superposition. The populations stay fixed and the two coherences are $`1/2`$ and $`e^{-2t}/2`$. The output trace distance is

```math
\tfrac12\left\|\rho_+(t)-\rho_-(t)\right\|_1
=\frac{1-e^{-2t}}2 .
```

Thus the generators differ by a finite, directly measurable effect. Scaling both generators by the same positive constant meets any positive strength cap and simply changes the clock. Since $`k(d-k)\ge d\min(r,d)/6`$, the two obstructions and the need for one input give the asserted lower bound.

For nine system levels, a qubit reference and three jumps, four preparations give at most sixteen constraints on eighteen complex entries. The [numerical example](../verification/check.py) uses rank-two states whose system supports together span all nine levels. At time one the extra superposition reveals trace distance about 0.43233.
