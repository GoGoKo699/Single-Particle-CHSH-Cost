# Reading map

[Worked tutorial](tutorial.md) · [Scientific statement](../science/README.md)

## Source bridge

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), the author's 2018 prepublication draft. Use §§2.1.3 and 2.3.1 to pass from a joint density operator to sector-conditioned effects. Here a binary observable is the difference of two effects and the block weight is a trace before normalization. The textbook supplies measurement calculus. The centered variational test and the two distinct resource optimizations are developed in the proof.

The first 12 steps connect the physical inputs with the mathematical question. The remaining 18 follow the proof from its local mechanism to the complete operational claim. Read each stage in order. Each row builds on the preceding step unless another dependency is named.

## Background

| Step | Question | Understanding target and connection | Source |
|---|---|---|---|
| M01 | What carries the signal? | Separate path occupancy from a particle's internal degrees of freedom. | [Model](../science/README.md) |
| M02 | What is the test statistic? | Combine four signed correlations into CHSH. | [Model](../science/README.md) |
| M03 | Which operations are allowed? | Keep every effect within a local total-number sector. | [Model](../science/README.md) |
| M04 | How should a binary answer be represented? | Subtract the two effects to obtain a contraction. | [§2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M05 | Why can phases be missing? | Project onto accessible sectors before tracing. | [§2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M06 | How much space remains in a sector? | List both ways the signal can contribute to the total. | [Model](../science/README.md) |
| M07 | What is the block probability? | Use the trace before normalizing the two alternatives. | [Model](../science/README.md) |
| M08 | Which correlations survive? | Find the transverse singular values and one exact anticorrelation. | [Model](../science/README.md) |
| M09 | What is the best block score? | Optimize a pair of orthogonal Bloch directions. | [Model](../science/README.md) |
| M10 | What does the budget restrict? | Separate a support bound from an expectation bound. | [Model](../science/README.md) |
| M11 | How does separability enter? | Write product components before scoring the mixture. | [Model](../science/README.md) |
| M12 | Which score is unattainably generous? | Reveal both sector indices to relax the local problem. | [Model](../science/README.md) |

## Research argument

| Step | Question | Understanding target and connection | Source |
|---|---|---|---|
| M13 | Why avoid a mean visibility converse? | Compare a convex average with the value at the mean. | [Deficit](../science/number-cost.md) |
| M14 | How is the penalty localized? | Rationalize the block deficit and retain its quadratic lower bound. | [Deficit](../science/number-cost.md) |
| M15 | How can a test function lower-bound a quotient? | Complete a square at each lattice edge. | [Deficit](../science/number-cost.md) |
| M16 | Where do the shifts enter? | Evaluate a single test on two one-step translates. | [Independent modes](../science/number-cost.md) |
| M17 | What does centering remove? | Cancel the two score means before squaring. | [Independent modes](../science/number-cost.md) |
| M18 | Why can variances add? | Use independence within each product component. | [Independent modes](../science/number-cost.md) |
| M19 | How are hard boundaries handled? | Keep poles beyond both possible one-step shifts. | [Independent modes](../science/number-cost.md) |
| M20 | What chooses the split? | Minimize the sum of inverse squared local widths. | [Independent modes](../science/number-cost.md) |
| M21 | What does fixing the total change? | Reduce the joint amplitude lattice to a line. | [Arbitrary references](../science/number-cost.md) |
| M22 | Why can totals be mixed? | Use linearity and total number conservation to bound each component. | [Arbitrary references](../science/number-cost.md) |
| M23 | Why consider a different differential equation? | Replace a support wall with a linear moment cost. | [Mean bound](../science/number-cost.md) |
| M24 | Which solution controls the tail? | Use the positive decaying Airy function and its logarithmic derivative. | [Mean bound](../science/number-cost.md) |
| M25 | How does the parameter set the cost? | Optimize a one-variable lower bound after scaling the mean. | [Mean bound](../science/number-cost.md) |
| M26 | Why allow a constant budget shift? | Cover small components before applying Jensen. | [Mean bound](../science/number-cost.md) |
| M27 | How does the physical measurement work? | Use the same local settings throughout the number sectors. | [Attainment](../science/number-cost.md) |
| M28 | Which states attain a hard cap? | Connect the sine eigenvector to neighboring coherence. | [Attainment](../science/number-cost.md) |
| M29 | How can finite packets approach a half-line state? | Truncate and dilate with slack in the mean. | [Attainment](../science/number-cost.md) |
| M30 | What changes under realistic budgeting? | Compare both penalty factors at fixed visibility. | [Model](../science/README.md) |
