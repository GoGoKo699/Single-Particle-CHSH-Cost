# A centered bound on number gradients

## Why optimizing the visibility is insufficient

At fixed total number a laboratory can deduce its partner's local total. It may then tune the measurement angle to each pair of neighboring amplitudes. Even at total number two the optimized average differs from the score obtained by inserting the average C into the two-qubit formula. To handle sector-dependent choices, sum the exact relaxed deficit. With A=√(1+v²), rationalizing the difference yields

```math
D\ge\sum_{i,j}\left[A(x+y)-\sqrt{A^2(x+y)^2-v^2(x-y)^2}\right]
\ge\frac{K_v}{2}\sum_{i,j}\frac{(x-y)^2}{x+y}.
```

Terms with zero denominator vanish. Replace the last quotient by any lower bound 2t(x−y)−t²(x+y) separately at each point. This is completion of a square.

## Independent modes

For a product component let I,J be independent reference occupations with laws p,q. Then x=pᵢ₋₁qⱼ and y=pᵢqⱼ₋₁. Write X=I/N, Y=J/N. For two smooth real functions h,k choose

```math
t_{ij}=N^{-1}\left[h(i/N)-k(j/N)-\mathbb E(h(X)-k(Y))\right].
```

The x term samples the test at (I+1,J), the y term at (I,J+1). By Taylor expansion their linear difference, summed and multiplied by two, is 2 E[h′(X)+k′(Y)]/N² up to O(N⁻³). Their combined square term is twice the variance of h(X)−k(Y) divided by N² to the same accuracy. Independence splits this variance into two, each bounded by a second moment. Thus

```math
N^2D/K_v\ge \mathbb E[h'(X)-h(X)^2+k'(Y)-k(Y)^2]-O(N^{-1}).
```

Centering eliminates any assumption about the mean score of either distribution. The remainder is uniform when first and second derivatives are bounded and first absolute moments of h(X), k(Y) are bounded. Indeed the change of each squared centered value is bounded by a constant times one plus its absolute value, divided by N.

Under a hard cap, if the individual maxima are uN and wN, then u+w≤1. For fixed positive ε set

```math
h(z)=-b\cot(b(z+\varepsilon)),\qquad b=\pi/(u+2\varepsilon).
```

Then h′−h²=b². Use the same formula with w for k. A step beyond each endpoint stays away from poles for large N, uniformly in u,w. The lower bound is minimized by equal widths saturating the budget. Let N grow before reducing ε to zero. This gives 8π².

## Arbitrary references

Total-number coherence is invisible because the signal has fixed total number and all effects commute with the sum. Decompose into fixed-total pure components. At total r, write p for the distribution on Alice's occupations. Then x=pᵢ₋₁ and y=pᵢ along the diagonal. The same dual calculation uses tᵢ=h(i/N)/N without the second mode function. Choosing the cotangent with u=r/N≤1 gives the constant π² under the hard cap. This bound and the product bound hold for mixtures because the score of any fixed measurement is linear.

## A mean bound changes the separable constant

For one product component take N equal to its actual mean total, allowing noninteger values. Choose λ positive and let

```math
f(z)=\mathrm{Ai}\!\left(\lambda^{1/3}(z+\varepsilon)-a\right),
\qquad h=k=-f'/f .
```

Ai is the decaying solution of the Airy equation. Its argument is above the first zero. The differential equation gives h′−h²=aλ^(2/3)−λ(z+ε). At positive infinity the standard Airy expansion gives h of order √z and bounded first two derivatives. On bounded intervals the ε shift excludes the pole. Hence the preceding remainder estimate applies using just the first number moment. The bound tends from below, as ε decreases, to 2aλ^(2/3)−λ. Its maximum is 32a³/27 at λ=(4a/3)³.

For arbitrary references the fixed-total result already bounds every component of total r. To pass both laws to mixtures, call the appropriate asymptotic coefficient C, including Kᵥ. For every positive η smaller than C, the component deficit at cost t is bounded below by (C−η)/(t+B)² for a sufficiently large fixed B. Large t follows from the uniform bounds. On every bounded cost range the deficit is bounded away from zero. For fixed totals this follows by finite-dimensional compactness. For products with bounded means, the occupations form a tight family, compact after closure in total variation. The nonnegative quotient sum is lower semicontinuous by finite truncation and cannot vanish since the two shifted laws cannot agree at the lowest occupied index. Jensen's inequality now handles any mixture with average cost at most N. For infinite-dimensional separable states one can equivalently cut off each mode locally, moving all excess to vacuum by a local channel. The resulting finite-dimensional separable states converge in trace norm without increasing the energy. The same bound passes to the limit.

## Measurements and states attaining the bounds

Use positive amplitudes. In each two-dimensional local sector take Alice's observables Z and X and Bob's corresponding sum and difference along −Z and X with coefficients 2cos θ and 2sin θ. At one-dimensional boundaries compress these same effects, allowing randomized binary answers. The average score is 2(cos θ + v V sin θ) with V the sum of √(xy). Hence the optimized score is 2√(1+v²V²), with deficit 2Kᵥ(1−V) to leading order.

For fixed total N, give occupation i on Alice's side amplitude proportional to sin(π(i+1)/(N+2)). A common phase convention fixes these real amplitudes. Adjacent overlap is cos(π/(N+2)) by the path eigenvector identity. For a separable cap split N nearly equally, use a sine packet on each local interval and multiply the two overlaps. An optional common phase twirl preserves these scores and separability. These constructions attain both hard-cap constants and the arbitrary mean constant.

For the remaining mean bound, take a normalized half-line Dirichlet ground state of −d²/dz²+λz. Its eigenvalue is aλ^(2/3) by scaling the decaying Airy solution, and its mean is the derivative (2a/3)λ^(−1/3) by differentiation of the eigenvalue equation. At the optimizer this is one half, with kinetic energy 16a³/27 per mode. Approximate by smooth compactly supported packets vanishing at zero with mean strictly below one half, using a cutoff and a slight dilation toward zero. Sampling amplitudes proportional to f(i/N) gives mean below N/2 for sufficiently large N. The identity twice one minus adjacent overlap equals the sum of squared first differences, with zero extension, gives a local deficit in overlap of the kinetic energy divided by 2N² to leading order by Riemann sums. Independent identical packets attain the claimed constant as the approximation is removed. The countable support of the analytical ground state requires no extra resource in these finite approximants.

[Model and theorem](README.md) · [Verification](../verification/README.md)
