# The cost of a separable phase reference in a Bell test

## The physical test

The signal has equal populations on the two states with one particle on just one side, and real off-diagonal entry v/2 between them, with fixed 0 < v ≤ 1. The perfect signal has v=1. Supply an independent two-mode reference, one bosonic mode per site. Each laboratory has a binary setting and gives an outcome ±1. Effects commute with local total number, including the signal. Allow shared classical randomness and arbitrary local sector operations. There is no communication, extra shared quantum system or rejection. Optimize the CHSH combination E₀₀+E₀₁+E₁₀−E₁₁.

Compare any joint reference with a separable one under either a hard support cap N on total reference number or an expectation bound N. Define the deficit from the unrestricted signal score and a visibility coefficient by

```math
D=2\sqrt{1+v^2}-S,\qquad K_v=\frac{v^2}{\sqrt{1+v^2}} .
```

## Sharp costs

For each optimized score the following constants multiply Kᵥ/N², with relative error tending to zero as N grows. Write a ≈ 2.338107 for the absolute value of the first negative zero of Ai.

| Resource | Hard total cap | Mean total cap |
|---|---:|---:|
| Arbitrary reference | π² | π² |
| Separable reference | 8π² | 32a³/27 |

At unit visibility Kᵥ is 1/√2. The cap on total number is essential to the factor eight. A cap independently imposed on each laboratory is a different budget. The reference can carry entanglement across number levels, but on its own each local number sector is one-dimensional. Reference-only measurements in this model cannot access a hidden entangled qubit.

## Reading a finite block

Dephase the total number locally. In block (i,j) there are at most two signal alternatives. For a pure reference with amplitudes r, put x equal to the squared modulus of r at (i−1,j), y at (i,j−1), treating missing amplitudes as zero. The block has mass (x+y)/2. Its normalized correlation matrix after phase alignment has singular values 1, vC, vC, where C=2√(xy)/(x+y).

Giving both laboratories both block indices can only help. The maximal two-qubit CHSH score in that relaxed problem is 2√(1+v²C²). Indeed extremal binary observables are projective. A constant observable yields at most 2 by compatibility. Otherwise Bob's sum and difference of Bloch directions are orthogonal, with lengths 2cos θ and 2sin θ. Optimizing Alice and θ gives twice the Euclidean norm of the two largest singular values. Edge blocks with only one alternative give 2.

This relaxation gives a converse. Attainment below uses only local sector information.

## Proof route

[A centered bound on number gradients](number-cost.md) gives the argument. [Prior work](../references/README.md) identifies the tools used. The [finite checks](../verification/README.md) probe the model and its boundary cases.
