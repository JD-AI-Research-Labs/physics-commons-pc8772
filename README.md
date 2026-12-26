# The planar cutoff for a Gaussian cylinder passage time

Proposed planar solution to [Physics Commons PC-8772](https://openrsi.foundation/openrsi-physics/#commons/p/PC-8772), [Chatterjee and Dey](https://arxiv.org/pdf/0911.5702) and [Auffinger, Damron and Hanson, Question 20](https://arxiv.org/pdf/1511.03262#page=72).

**The cutoff exponent in the plane is $2/3$, and the Gaussian limit fails at the cutoff itself.** We use the recent unrestricted estimates of [*Fluctuations and curvature in planar first-passage percolation*, Theorem A](https://hexagonmath.org/pdf/2612.02098v1#page=1) as input. The [source and verification record](log.md) identifies precisely what is used. The cylinder argument below is a proposed mathematical proof for expert review.

## Statement

Give the undirected nearest-neighbour edges of $\mathbb Z^2$ independent nonnegative weights of common law $F$. Assume a finite exponential moment and usefulness. Thus the mass at the minimum of the support is below $1/2$ if the minimum is zero, and below the oriented bond threshold otherwise. This includes the mass condition in the question with a finite exponential moment.

For integer half-width $h\ge1$ let $a_n(h)$ be the infimum of times of paths from $(0,0)$ to $(n,0)$ in the infinite cylinder $\mathbb Z\times[-h,h]$. For real widths take the integer part. Normalize by subtracting the expectation and dividing by the standard deviation of this same variable.

* For any $h=h_n\to\infty$ with $h=o(n^{2/3})$, the normalized time converges to the standard Gaussian. Its variance is of order $n/\sqrt h$.
* For $h_n=\lfloor n^\alpha\rfloor$ with any fixed $\alpha\ge 2/3$, the normalized time does **not** converge to the standard Gaussian. Its variance is of order $n^{2/3}$.

Thus $\gamma_F(2)=2/3$ for these laws. We do not settle dimensions three and higher or the full finite-moment class. Nor do we identify the limiting law at critical width.

## Inputs

Let $T$ denote unrestricted passage time, $\nu$ its time norm and $\mu=\nu(e_1)$. Write $g(z)=\nu(1,z)$. We use the following three inputs, with constants uniform over nonzero lattice displacements $x$ and $t\ge1$.

1. $\mathbb E T(0,x)-\nu(x)\asymp |x|^{1/3}$ and $\operatorname{sd}T(0,x)\asymp |x|^{1/3}$.
2. $\Pr\{|T(0,x)-\nu(x)|>Ct^2|x|^{1/3}\}\le e^{-t}$.
3. $g$ is twice continuously differentiable with $0<c\le g''\le C$ on $[-1,1]$.

By symmetry $g'(0)=0$, so $c' b^2/s\le\nu(s,b)-\mu s\le C'b^2/s$ for $|b|\le s$. For arbitrary $b$ one has $\nu(s,b)\ge\mu |s|$ by convexity and reflection symmetry. Any fixed finite-moment norm of the point error in input 2 is bounded by a constant times $|x|^{1/3}$. Throughout, $\asymp$ means upper and lower bounds by fixed positive multiples.

## Proof map

1. [Rectangle estimates](boxes.md). At length $L$ of order $h^{3/2}$, a path through the rectangle can join any two prescribed rows at cost at most $\mu L$ plus an error of order $\sqrt h$ in every fixed moment norm, uniformly even over rows on the walls. The proof uses dyadic joins and a confinement estimate at the natural scale.
2. [Slow slabs and the CLT](fluctuations.md). A positive lower bound on the mean error in input 1, applied to exterior targets, gives slow crossings with positive probability for **all** choices of endpoint rows at once. Independent slab projections supply the variance lower bound. Resampling gives a fourth-moment upper bound. These estimates allow the use of independent long blocks with negligible joining cost.
3. [At and above the cutoff](fluctuations.md#4-failure-at-and-above-the-cutoff). If a Gaussian limit held, sufficiently fast segments could be concatenated with probability at least exponential in their number. The same event would require a Gaussian tail smaller than this lower bound.

In particular no monotonicity of the crossing variance with cylinder width, lower bound on wandering or convergence to a scaling limit is assumed.

## Reproduction and contributions

The [finite checks](verify.py) use Python 3.11 and the standard library. Run

~~~sh
python3.11 -IB -W error verify.py
~~~

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. See [licensing](LICENSE.md).
