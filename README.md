# The cost of a separable phase reference in a Bell test

**How much does a separable reference cost in a single-particle Bell test?**

Two laboratories split a particle between them. Local particle-number conservation makes a phase reference essential. Both laboratories can choose a different measurement in every local number sector. They give one binary answer on every trial.

**For a single-particle Bell test with one reference mode per site and total reference cap N, separability multiplies the optimal leading CHSH deficit by eight even with sector-dependent measurements.**

The score deficit is measured from 2√2. With only a mean total number bound, the penalty factor falls to about 1.535. The reference has a single mode on each side, so extra degeneracies cannot carry a separate Bell pair.

## Read and reproduce

- [Model and result](science/README.md) · [A centered bound on number gradients](science/number-cost.md)
- [Worked tutorial](learning/tutorial.md) · [30 milestones and source bridge](learning/README.md)
- [Related work](references/README.md) · [Bibliography](references/references.bib) · [Reader guide](llms.txt)

From the repository root with Python 3.11 or later, run

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

[Expected output and test boundaries](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
