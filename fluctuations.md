# Fluctuations and the cutoff

Use the notation and input bounds of the [statement](README.md) and estimates (1)–(6) of [the rectangle argument](boxes.md). All probabilities and costs refer to independent undirected edges. Positive association for events increasing in the weights follows by conditioning one independent coordinate at a time and using nonnegative covariance of two increasing functions of one variable. It holds also for decreasing events, and for countably many edges by finite conditional expectations and convergence.

## 1. Slow rectangles with positive probability

For any fixed $D,B>0$, whenever $h\le D s^{2/3}$ and $s$ is sufficiently large, the free crossing of the length-$s$ rectangle satisfies
$$
 \Pr(X\ge\mu s+B s^{1/3})\ge p_{D,B}>0 . \tag{7}
$$
In particular this is a bound for the minimum over **both** rows of the two ends, with no union loss increasing in $s$.

First prove the assertion with a small universal $B_0>0$. For a pair of sites with horizontal separation between $s$ and $2s$ and row separation at most $2D s^{2/3}$, let $Y$ be their unrestricted time minus the time norm of the displacement. For sufficiently large $s$ the lower mean bound gives $\mathbb E Y\ge c s^{1/3}$ and the second moment is at most $C s^{2/3}$ by the point tails. The constants can be independent of $D$ once $s$ is large enough. Therefore
$$
 \Pr(Y\ge c s^{1/3}/2)\ge p_0>0
$$
by Cauchy–Schwarz. This is where the lower bound on the **nonrandom** error enters the proof.

Choose $l=\lfloor\epsilon s\rfloor$ with small fixed $\epsilon>0$. Cover each end column by intervals of at most $\lfloor l^{2/3}\rfloor$ consecutive sites and choose a representative row in each. For one pair of intervals place two exterior targets at those rows and columns $-l,s+l$. With probability at least $p_0$ their unrestricted time exceeds $\mu(s+2l)$ by at least $c s^{1/3}/2$. On each side the worst unrestricted join from the interval to its target exceeds $\mu l$ by at most $c s^{1/3}/8$ except with probability at most $p_0/4$, by (2) at scale $l$ and a sufficiently small choice of $\epsilon$. Subtract these two costs. With probability at least $p_0/2$, **every** crossing between the two intervals costs at least $\mu s+c s^{1/3}/4$.

The latter condition on rectangle paths is itself increasing. Apply positive association to it for all pairs of intervals. The number of pairs is bounded in terms of $D,\epsilon$ only. This proves (7) for $B_0=c/4$, with a probability allowed to depend on $D$. We did not require independence between the auxiliary joins and the long passage.

For general $B$, split the rectangle into a fixed number $j$ of consecutive rectangles of lengths $\lfloor s/j\rfloor$ or $\lceil s/j\rceil$. Use the small-$B_0$ assertion with width parameter $D(2j)^{2/3}$. Simultaneous success has probability bounded below by a positive constant, by association. Any crossing contains, in order, a crossing of every subrectangle, by taking the last visit to its left column before first hitting its right column. Their costs add to at most the total original cost. Since
$$
 B_0\sum_{i=1}^j s_i^{1/3}\ge 2^{-1/3}B_0 j^{2/3}s^{1/3},
$$
choosing $j$ large and then $s$ sufficiently large proves (7). No assertion uniform in $B$ is needed.

## 2. Variance and fourth moment for long free crossings

Assume $h\to\infty$ and put $L=\lfloor h^{3/2}\rfloor$. Split a rectangle of length $N\ge L$ into $m=\lfloor N/L\rfloor$ slabs with lengths $L\le s_i\le 2L$ differing by at most one. Give a slab the edges of its rectangle except the vertical edges on its end columns. Let $X_i,U_i$ be its free crossing and worst transfer as in (5)–(6). These slab variables are independent across slabs. The unused vertical edges on the separating columns may be present in the full model.

Let $F$ be either the free crossing of the full rectangle or the point passage $a_N(h)$ in the infinite cylinder. In both cases
$$
 c m L^{2/3}\le\operatorname{Var}F\le C m L^{2/3},
 \qquad
 \mathbb E|F-\mathbb E F|^4\le C m^2 L^{4/3}. \tag{8}
$$

To see the effect of replacing slab $i$, fix all other edges. For any two interiors $w,w'$ one has
$$
 F(w')-F(w)\le U_i(w')-X_i(w). \tag{9}
$$
On any nearly optimal old path cut from the very first visit to the left column of the slab through the very last visit to its right column. The removed part costs at least $X_i(w)$ since it contains a crossing with no end-column edges. Everything retained avoids the changed edges. Replace the removed part by a new transfer with the same endpoints. Let the approximation error tend to zero. This also handles paths making arbitrarily many returns and paths leaving the longitudinal interval.

For the lower bound condition separately on the interior of each slab. By (5), with probability at least $1/2$ one has $U_i\le\mu s_i+B s_i^{1/3}$ for a fixed sufficiently large $B$. By (7) the probability of $X_i\ge\mu s_i+(B+1)s_i^{1/3}$ is uniformly positive. Equation (9), integrated over the common outside, separates the two ranges of conditional means by at least $s_i^{1/3}$. Comparing two independent copies gives
$$
 \operatorname{Var}(\mathbb E[F\mid w_i])\ge c L^{2/3}.
$$
The centred conditional means are orthogonal for distinct slabs by independence. Their sum is the orthogonal projection onto the sum of the individual centred subspaces. This proves the variance lower bound.

For the upper bounds first take the full free crossing. Assign each vertical edge on an interior separating column to just one adjacent slab, and now resample the enlarged slabs independently. Inequality (9) is unchanged because nothing outside the removed path segment uses even the vertical edges on its end columns. Swapping the two realizations and applying (5)–(6) bounds the fourth-moment norm of each resampling difference by $C L^{1/3}$. The edge sets left outside, on the two external end columns, do not affect a free crossing.

Reveal the enlarged slabs in order. Each martingale increment has fourth-moment norm at most $b=C L^{1/3}$ by conditional Jensen applied to the independent resampling difference. If the preceding centred sum has fourth-moment norm $a$, the new fourth moment is at most
$$
 a^4+6a^2b^2+4ab^3+b^4\le (a^2+4b^2)^2.
$$
This follows by expansion, conditional centring of the linear term and Hölder. Iteration gives the fourth-moment upper bound, hence the variance upper bound too.

The infinite-cylinder point passage is at least the free rectangle crossing. It exceeds it by at most the sum of $U_i-X_i$ for the first and last slabs, counted just once if $m=1$. Indeed replace the initial part up to the **first** arrival at the end of the first slab, and the final part after the **last** visit to the start of the last slab, using transfers to enforce row zero at both external ends. The two cuts are ordered, and each deleted part contained a full slab crossing. The resulting path is in the rectangle. This $O(L^{1/3})$ bound in fourth-moment norm gives the same upper estimates for the point passage, completing (8).

## 3. Gaussian limit below the cutoff

Take any integer sequence $h=h_n\to\infty$ with $h=o(n^{2/3})$. Then $m=\lfloor n/L\rfloor\to\infty$. Group the slabs above into $k=\lfloor m^{1/4}\rfloor$ consecutive blocks with counts differing by at most one. Write $Y_j$ for the free crossing of block $j$, using no vertical edges on its external columns. These are independent. For a block of $b_j$ slabs, (8) applies with $m$ replaced by a quantity comparable to $b_j$, since its total length is between $b_jL$ and $2b_jL$.

Put $Z=\sum_j Y_j$. Then $\operatorname{Var}Z\asymp m L^{2/3}$ and the sum of fourth centred moments divided by the squared total variance is $O(1/k)$. The Lyapunov theorem gives the normalized Gaussian limit for $Z$.

Each path in the infinite cylinder contains a crossing of each block in order. Conversely use the endpoint repair of §2 on the first and last slabs of each block to concatenate at row zero. Thus
$$
 0\le a_n(h)-Z\le\sum_{\text{end slabs of blocks}}(U_i-X_i),
 \qquad
 \|a_n(h)-Z\|_2=O(kL^{1/3})=o(\sqrt{\operatorname{Var}Z}).
$$
Subtracting expectations and using the triangle inequality for standard deviations proves the claimed CLT with its own mean and variance. The same proof covers the free rectangle crossing and the rectangle passage between prescribed endpoint rows.

## 4. Failure at and above the cutoff

For fixed $\alpha\ge2/3$ take $h_n=\lfloor n^\alpha\rfloor$, $F_n=a_n(h_n)$. There are constants $C,c>0$ with
$$
 0\le \mathbb E F_n-\mu n\le C n^{1/3},
 \qquad c n^{1/3}\le\operatorname{sd} F_n\le C n^{1/3}. \tag{10}
$$
The lower mean bound follows from the unrestricted time. For the upper moment around $\mu n$, use the unrestricted lower tail and a rectangle transfer of half-width $\lfloor n^{2/3}\rfloor$ by (5). For $\alpha=2/3$, (8) gives the lower standard deviation bound. For $\alpha>2/3$, use (3) with $s=n,b=0$ and $R$ any fixed large number. The probability of a discrepancy between $F_n$ and the unrestricted point time tends to zero, first taking an upper limit and then increasing $R$. By the fourth-moment bounds around $\mu n$ their difference has second-moment norm $o(n^{1/3})$. The unrestricted lower standard deviation estimate therefore transfers to $F_n$.

Suppose the centred, variance-normalized variables converge to a standard normal. By (10), for all large $l$,
$$
 \Pr(F_l<\mu l-l^{1/3})\ge p>0
$$
since the standardized thresholds are bounded below. Fix a positive integer $j$. For $n=jl$, concatenate $j$ fast paths of displacement $(l,0)$ using the common axis and translated cylinders of half-width $h_l\le h_n$. Their success events are all decreasing, so positive association gives
$$
 \Pr(F_{jl}<\mu jl-j\,l^{1/3})\ge p^j .
$$
By (10) this event requires a standardized fluctuation below $-j^{2/3}/C$. Letting $l\to\infty$ for each fixed $j$, Gaussian convergence would imply
$$
 p^j\le\Phi(-j^{2/3}/C)\le \exp(-j^{4/3}/(2C^2)).
$$
This fails for large $j$. Thus the Gaussian limit fails also at the boundary exponent. No identification of a limiting distribution in a critical strip is required.
