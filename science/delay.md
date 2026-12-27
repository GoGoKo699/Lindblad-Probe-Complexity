# One observation time with finite accuracy

[Preparation theorem](README.md) · [Slope reconstruction](experiment.md) · [Lower bound](hidden.md)

Assume a known positive cap $`B`$ on the induced Frobenius norm of both generators. This norm stays the same after tensoring with identity, since the Frobenius norm is Euclidean on matrix entries. Set $`h\gt0`$ for the observation time. Denote by $`\zeta`$ the largest joint output trace norm discrepancy at that time on the chosen list.

## A relative remainder

A bound on the separate linearization errors of two generators would leave a fixed bias. Instead telescope the difference of each pair of powers in the exponential series. At order $`j`$ the difference consists of $`j`$ products with one factor $`\Delta=\mathcal K-\mathcal L`$ and $`j-1`$ factors of norm at most $`B`$. Summing from order two gives

```math
\left\|\frac{e^{h\mathcal K}-e^{h\mathcal L}}{h}-\Delta\right\|_{2\to2}
\le(e^{hB}-1)\|\Delta\|_{2\to2}.
```

Each input has Frobenius norm at most one. A joint output can lose a factor $`\sqrt{da}`$ in converting Frobenius norm to trace norm. The [slope discrepancy](experiment.md) thus satisfies

```math
\eta\le \zeta/h+\sqrt{da}\,(e^{hB}-1)\|\Delta\|_{2\to2}.
```

Use $`L=61gd^{3/2}`$ from the slope bound. For the following range of times, $`e^{hB}-1\le2hB`$ and the second term after multiplication by $`L`$ can be absorbed.

```math
0\lt h\le\frac{1}{4BL\sqrt{da}}
\quad\Longrightarrow\quad
\|\Delta\|_{2\to2}\le\frac{2L}{h}\zeta .
```

Consequently the same preparation count suffices at a single known delay. The hidden pairs can both be slowed to obey the cap, so the order remains necessary. Without a cap, a Hamiltonian with energy difference $`2\pi/h`$ can already alias zero on a two-level system.

## Precision and repetitions

If every reconstructed output has trace norm error at most $`\epsilon`$, any capped physical fit within this tolerance has generator error at most $`4L\epsilon/h`$. A minimizer of the maximum residual exists. In the finite-dimensional space of maps the physical cone is closed, for example by the GKSL condition of trace annihilation, Hermiticity preservation and positive Choi compression orthogonal to the maximally entangled vector. Equivalently, in the fixed traceless basis the compressed Choi matrix recovers the positive coefficient matrix continuously. The cap then gives compactness. Computing a global minimizer of this exponential fit may be expensive.

For target induced Frobenius error $`\tau`$, one may take $`\epsilon\le\tau h/(4L)`$. A simple repetition bound follows with $`D_0=da`$. Estimate diagonal projectors and the real and imaginary two-level observables separately. Each has operator norm at most one. Entry errors at most $`\epsilon/D_0^{3/2}`$ suffice by summing squared entries and converting to trace norm. With fresh independent trials, Hoeffding's inequality and a union bound over the $`m`$ inputs and all observables give

```math
O\!\left(m D_0^5\epsilon^{-2}\log(2mD_0^2/\delta)\right)
```

total repetitions for failure probability at most $`\delta`$ conditional on a good design, for $`0\lt\epsilon,\delta\lt1`$. The [Gaussian design](frames.md) has a separate failure probability. This bound illustrates the cost of tomography. It makes no optimality claim for repetitions, implementation depth or processing time.
