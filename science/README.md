# How many preparations identify a generator?

[Overview](../README.md) · [Hidden dynamics](hidden.md) · [Stable measurements](frames.md) · [Experiment](experiment.md)

An experimenter can use a well calibrated state many times, vary the waiting time and measure every output entry. Is there a price for using too few different states? The obstruction is a coherence whose equation of motion closes on itself. The state may populate every level and still have exactly zero amplitude in that observable throughout the experiment.

## Experiment and quantifiers

A system of dimension $`d\ge 2`$ has a time-independent generator

```math
\begin{aligned}
\mathcal L(X)&=D X+X D^\dagger+\sum_j J_j X J_j^\dagger,\\
D&=-iH-\tfrac12\sum_j J_j^\dagger J_j,\qquad H=H^\dagger .
\end{aligned}
```

This is the Gorini–Kossakowski–Sudarshan–Lindblad (GKSL) form. The unknown is the linear map. Different lists of jumps can represent the same map. Dissipative rank is the minimum number of traceless jumps, with any Hamiltonian allowed. Subtracting the scalar part of a jump adds only a commutator to the dissipator, as expansion shows. We assume a rank bound $`1\le r\le d^2-1`$ and impose no locality or known eigenbasis.

Choose one list of $`m`$ density operators on the system and an inert $`a`$-dimensional reference, with $`1\le a\le d`$. Their joint ranks are at most $`1\le s\le da`$. Each mixture is one density operator with its label and purifier discarded. A retained register must be included in the reference. The list is fixed before acquiring data. It must work simultaneously for every allowed generator, even when the competing explanation has **arbitrary** dissipative rank.

For each state $`\rho_i`$, the data are either the entire joint derivative at zero or the full output trajectory

```math
Y_i(t)=(e^{t\mathcal L}\otimes\mathrm{id}_a)(\rho_i),\qquad t\ge0 .
```

Each time uses a fresh preparation. There is no intervention, continuous monitoring of the bath or adaptive choice of later inputs. Full tomography and precise timing are idealized initially. Only distinct joint preparations count toward $`m`$. Denote the two respective minimum list sizes by $`m_{\rm slope}`$ and $`m_{\rm path}`$.

## Preparation theorem

Write $`R=\min(r,d)`$. With universal positive constants,

```math
\begin{aligned}
M&=\max\left\{1,\frac{d}{as},\frac{dR}{a^2}\right\},\\
c M&\le m_{\rm path}\le m_{\rm slope}\le C M .
\end{aligned}
```

The middle inequality follows by differentiation. The [lower bound](hidden.md) constructs two allowed generators with the same trajectories. For the upper bound, [a uniform matrix estimate](frames.md) controls the response of every output projector, and [a preparation scheme](experiment.md) implements all those tests with the same list. Linear feasibility over the GKSL cone recovers the generator. A norm bound also allows a [single short delay](delay.md) in place of derivatives with polynomial error amplification. The number of repetitions then depends on the requested precision.

## Three regimes

- With no reference, even mixtures of unrestricted rank require order $`dR`$ preparations. At fixed rank this is linear. A generic device can be easier than the worst member of a growing rank class.
- For $`r=1`$, $`d=n^2`$ and $`a=n`$, pure probes require order $`n`$. Mixtures of rank up to $`n`$ suffice in constant number. Mixing broadens the system support tested by the same number of reference blocks. Preparing these mixtures and resolving their correlations still costs resources.
- At $`a=d`$ one maximally entangled input suffices. Its derivative contains every matrix unit response in a separate block. With $`r\ge d`$ the law agrees in order with testing a full operator space using $`a^2`$ blocks per preparation.

The theorem concerns a uniform list. A random design that works with high probability separately for each fixed device has a different quantifier order. Likewise, restricting both the Hamiltonian and jumps to a known model can reduce the cost. See [related work](../references/RELATED_WORK.md) for the scope of earlier methods.
