# Finite checks

Run [check.py](check.py) from the repository root with Python 3.10 or later and NumPy.

```bash
python3 verification/check.py
```

The script uses fixed random seeds. The choice of singular vectors can vary across systems, so compare the predicted contrasts and tolerances below.

- **Hidden decay.** Four rank-two preparations of a nine-level system and a two-level reference jointly cover all nine system levels. The script finds a two-dimensional complex null space and constructs two generators with three jumps each. It checks every reference block of the four output derivatives and of the evolved states at times 0.1, 1 and 3 by dense matrix exponentiation. On a separate input, half the trace norm of the derivative difference is 1. The three output trace distances round to 0.090634623, 0.432332358 and 0.498760624.
- **Readout.** An explicit joint derivative supplies the reference matrix for a rank-three input. The test checks the transpose convention against the adjoint generator. A separate pure input tests recovery of a seven-column compression using four reference levels and then using scalar polarization. Each physical input is normalized separately.
- **Weighted polar decomposition.** Twelve complex Hermitian examples include repeated eigenvalues, unequal magnitudes spanning up to eight orders, and a positive tail ending in a short block. Each example combines a near-isometry and a rare singular contraction. Exact multiplicities avoid storing duplicate matrices. The tests integrate lower bounds on singular-value counts, check the weighted polar identity and replacement error, then project away the negative image to test the surviving positive trace.

The absolute tolerances are 1e-11 for equalities and 1e-9 for inequality violations. The constructed examples test the [deterministic frame argument](../science/frames.md). They give no estimate of the probability that random Gaussian frames meet its hypotheses. The [scientific account](../science/README.md) gives the general arguments.
