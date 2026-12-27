# Stable measurements of a signed matrix

[Theorem](README.md) · [Physical implementation](experiment.md) · [Sources](../references/RELATED_WORK.md)

A scalar output test pulls back to a Hermitian matrix on the input. The difference between two such matrices may have full rank. What helps is that one sign occupies very few dimensions. This page proves a uniform bound for that setting. It is useful to allow an intermediate width larger than the available reference. The [experiment](experiment.md) implements that width by splitting probes.

## Matrix estimate

Fix $`1\le k\le d`$ and a positive integer $`t`$. Let $`b\ge A t k`$ and $`n b t\ge A d`$ for a sufficiently large universal constant $`A`$. Draw independent $`b\times td`$ complex Gaussian matrices $`G_i`$, with independent circular entries of mean zero and variance $`1/b`$. Write $`G_i=[G_{i1}\ \cdots\ G_{it}]`$. Define

```math
\begin{aligned}
F_i(X)&=G_i(I_t\otimes X)G_i^\dagger,\\
E(X)&=\frac{1}{nt}\sum_{i=1}^n\|F_i(X)\|_1 .
\end{aligned}
```

Here $`\|\cdot\|_1`$ is trace norm, $`\|\cdot\|_F`$ is Frobenius norm and $`\|\cdot\|_\infty`$ is operator norm. With probability at least $`1-\exp(-c nbt)`$ for a universal $`c\gt0`$, simultaneously for every Hermitian $`X`$ with at most $`k`$ negative eigenvalues,

```math
\tfrac1{10}\|X\|_1\le E(X)\le 1.01\|X\|_1 .
```

The proof first controls how many directions a compression can lose. Then it handles nonuniform eigenvalues by comparing with an isometry chosen separately for each spectrum. Finally it bounds the positive tail that could otherwise hide a low-rank negative part.

## Uniform control on small subspaces

We use two events. First,

```math
S=\frac1{nt}\sum_{i,l}G_{il}^\dagger G_{il},
\qquad \|S-I_d\|_\infty\le 0.01 .
```

For any fixed unit vector its quadratic form is the average of $`nbt`$ independent mean-one exponential variables. A Chernoff bound at deviation 0.005 and a Euclidean quarter-net of size at most $`9^{2d}`$ give this event except with probability exponentially small in $`nbt`$. Indeed the maximal absolute quadratic form on the net is at least half the operator norm of the centered matrix. Splitting a Hermitian matrix into its two signs now gives the claimed upper bound on $`E`$ for all Hermitian matrices.

Second, for every isometry $`V:\mathbb C^j\to\mathbb C^d`$ with $`j\le\min(d,3k)`$, set $`B_i=G_i(I_t\otimes V)`$ and $`q=tj`$. We claim

```math
f(V)^2=\frac1{nq}\sum_{i=1}^n\sum_{h=1}^{q}
(\sigma_h(B_i)-1)^2\le 10^{-6}.
```

For fixed $`V`$ the matrices are standard Gaussian arrays with variance $`1/b`$. The inner sum is at most $`\|B_i^\dagger B_i-I_q\|_F^2`$. Each of the $`q^2`$ centered entries has mean square $`1/b`$, so $`\mathbb E f(V)\le\sqrt{q/b}`$. Take $`A`$ large enough to make this at most 0.00025.

The square root of the unnormalized sum is distance to a product of isometries, by singular value decomposition. It is 1-Lipschitz. Thus as a function of independent real standard normal coordinates, $`f`$ is $`1/\sqrt{2bnq}`$-Lipschitz. [Gaussian concentration](../references/RELATED_WORK.md) bounds the chance of exceeding 0.0005 by $`\exp(-c_0 bnq)`$ for a fixed positive $`c_0`$.

Take a Frobenius net of radius $`10^{-4}\sqrt j`$ on the isometries. Packing disjoint half-radius balls in the ambient real space gives at most $`20001^{2dj}`$ points. On the first event the distance inequality gives

```math
|f(V)-f(W)|\le \sqrt{1.01/j}\,\|V-W\|_F .
```

This follows by summing $`\|G_{il}(V-W)\|_F^2`$. A union bound over the nets and then a geometric sum over $`j`$ prove the claim after increasing $`A`$. These constants favor a transparent proof over a small design.

Consequently the average number of singular values at least 0.99 is at least $`0.99q`$. This is an aggregate statement. Individual compressions may have a kernel.

## Unequal eigenvalues and cancellations

Suppose first that $`X=V\Lambda V^\dagger`$ has rank at most $`3k`$, with diagonal real $`\Lambda`$. Set $`D=I_t\otimes|\Lambda|`$ and $`T=\mathrm{Tr}(D)=t\|X\|_1`$. For each $`u\gt0`$, restrict to the eigenvectors with absolute eigenvalue at least $`u`$. If their number is $`j_u`$, the previous event gives, on average, at least $`0.99 t j_u`$ singular values of $`B_iD`$ at least $`0.99u`$. Indeed restricting columns cannot increase a given singular value, and scaling these columns increases each restricted singular value by a factor at least $`u`$. Integrating counts over thresholds gives

```math
\frac1n\sum_i\|B_i D\|_1\ge (0.99)^2 T .
```

Choose a rectangular isometry $`Q_i`$ from the polar decomposition of $`B_iD`$, extending on a kernel if necessary. It satisfies $`\mathrm{Re}\,\mathrm{Tr}(Q_i^\dagger B_iD)=\|B_iD\|_1`$. Expanding the square and using the upper frame bound yields

```math
\frac1n\sum_i\|(B_i-Q_i)\sqrt D\|_F^2
\le (1.01+1-2(0.99)^2)T\lt 0.05T .
```

Let $`L=I_t\otimes\Lambda`$. Replace the left and right factors of $`B_i L B_i^\dagger`$ successively by $`Q_i`$. Write $`L=\sqrt D\,\mathrm{sign}(L)\sqrt D`$. The trace norm of a product is at most the product of the Frobenius norms. Cauchy–Schwarz across the list bounds the average replacement error by

```math
\sqrt{0.05}\,(\sqrt{1.01}+1)T\lt T/2 .
```

Each $`Q_i L Q_i^\dagger`$ has trace norm $`T`$. Dividing by $`t`$ proves $`E(X)\ge\|X\|_1/2`$ for this rank range.

## An unrestricted positive part

For a general allowed $`X`$ project each compressed output off the range of its negative part, meaning the image under $`G_i`$ of the repeated negative eigenspace. The removed dimension is at most $`tk`$. The projected positive trace is a lower bound on the original trace norm.

Group positive eigenvalues in decreasing order into blocks of size $`2k`$, with a possible short last block. For every full block, uniformly over the removed spaces, the surviving squared Frobenius norm of its repeated frame averages at least

```math
(0.99)^2(0.99\cdot 2tk-tk)\ge 0.4\cdot 2tk .
```

Indeed a rank-$`tk`$ projection can remove at most the energy in the largest $`tk`$ singular values. Multiply by the smallest eigenvalue of this block. After division by $`t`$, this gives at least 0.4 times the trace of the next block. The traces of the projected positive contributions add. Hence the positive tail $`P`$ after the first $`2k`$ positive eigenvalues satisfies $`\|P\|_1\le2.5E(X)`$. This also holds when the tail is empty.

The remainder $`X-P`$ has rank at most $`3k`$. Apply the preceding estimate and the triangle inequality to obtain

```math
\begin{aligned}
\|X\|_1&\le 2E(X-P)+\|P\|_1\\
&\le 2E(X)+3.02\|P\|_1\le 10E(X).
\end{aligned}
```

Both events concerned the matrices alone. The conclusion is therefore simultaneous over all input matrices and all output tests in the [physical reconstruction](experiment.md).
