# Lindblad probe complexity

**Can watching a quantum system longer replace preparing more starting states?** For a fixed list that must identify every allowed generator, even complete time traces require the same order of preparations as initial rates alone.

Consider a device with $`d`$ levels, an unknown Hamiltonian and at most $`r`$ independent noise operators. A laboratory keeps an isolated reference of dimension $`a`$. Each joint input can be mixed, with rank at most $`s`$. The laboratory discards any mixing label and measures the full joint output. The minimum number of distinct inputs scales as

```math
\Theta\!\left(\max\left\{1,\frac{d}{as},
\frac{d\,\min(r,d)}{a^2}\right\}\right).
```

## What mixing buys

Take a device with $`n^2`$ levels and one noise operator. The number of distinct preparations depends on which registers the laboratory can keep.

| Accessible reference | Allowed joint inputs | Preparations up to constant factors |
| --- | --- | --- |
| None | Any | $`n^2`$ |
| $`n`$ levels | Pure | $`n`$ |
| $`n`$ levels | Rank up to $`n`$ | Constant |
| $`n^2`$ levels | Pure | One maximally entangled input suffices |

A pure input with an $`n`$-level reference can occupy at most $`n`$ independent system directions. A mixture can cover many more while keeping the same reference. The savings count distinct density operators. Producing mixtures, repeating the experiment and measuring all output entries can still be costly.

## How the bounds meet

1. [Find the missing coherence](science/hidden.md). With too few inputs, two physical generators can agree forever on every observed state. A different input separates them by trace distance 0.43233 at time one.
2. [Choose the inputs](science/experiment.md). Draw Gaussian arrays, convert them to normalized joint states and fit a physical generator to their measured slopes. A [matrix inequality](science/frames.md) rules out all competing physical generators, even ones with more noise operators.
3. [Use one finite delay](science/delay.md). With a known strength bound, a short common waiting time gives a stable inverse. The repetition bound is sufficient and may be loose.

Start with the [precise model and theorem](science/README.md). The list is chosen in advance. No active controls, basis promises or bath measurements are assumed. [Related work](references/RELATED_WORK.md) compares this resource with channel queries, observable counts and identification of specific devices.

## Learn and reproduce

The [bridge to Lidar's lecture notes](learning/LIDAR_BRIDGE.md) introduces the generator and reference conventions. The [30 milestones](learning/MILESTONES.md) connect these ideas to the proof. The [reading guide](llms.txt) maps specific questions to files.

With Python 3.10 or later and NumPy, run

```bash
python3 verification/check.py
```

The [finite checks](verification/README.md) cover the nine-level example, input normalizations and matrix estimates. The general bounds follow from the proofs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
