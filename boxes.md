# Joining arbitrary boundary rows at KPZ cost

Use the [three inputs and notation](README.md). Write $T$ for unrestricted passage time, $\mu=\mu(e_1)$ for the axial time per step, and $\nu$ for the time norm. Throughout, $s$ denotes a positive integer longitudinal scale. Constants in moment estimates may depend on the moment and fixed geometric ratios but never on $s$. We claim bounds in every fixed finite $L^p$, $p\ge1$. It suffices to prove them for arbitrarily large $p$.

The point-to-point bounds and curvature imply
$$
 \|(T(u,v)-\mu l)_+\|_p\le C_{p,D} s^{1/3}
 \quad\text{if}\quad l=v_1-u_1\asymp s,\quad |v_2-u_2|\le D s^{2/3}. \tag{1}
$$
In fact the deterministic excess over the axial cost is $O_D(s^{1/3})$ by the upper quadratic bound. The same moment estimate holds for the absolute difference. Fixed bounded scales can always use coordinate paths for the upper estimate.

## 1. Uniform upper estimate to a point ahead

Suppose a set of lattice sites has longitudinal extent at most $D s$ and transverse extent at most $D s^{2/3}$. Let $v$ be a fixed target such that the horizontal distances from the sites to $v$ are all between $c s$ and $D s$ in the same direction, and the vertical distances at most $D s^{2/3}$, for constants $D>c>0$. Then
$$
 \left\|\max_z(T(z,v)-\mu |z_1-v_1|)_+\right\|_p\le C_{p,c,D}s^{1/3}. \tag{2}
$$

Assume the target is to the right. For sufficiently large $s$ start with a power of two $r_0$ between $cs/32$ and $cs/16$. Use successive halves $r=r_0,\dots,1$. Map $z$ to
$$
 z[r]=\left(r\lceil z_1/r\rceil+4r,\;
 d_r\lfloor z_2/d_r\rfloor\right),\qquad d_r=\lceil r^{2/3}\rceil .
$$
Travel from $z$ to $z[1]$, then through the scales in increasing order and from $z[r_0]$ to $v$. Every horizontal increment is positive. For a step from scale $r$ to $2r$ it is between $3r$ and $6r$, with vertical change at most $C r^{2/3}$. At a given scale there are at most $C(1+s/r)^{5/3}$ distinct ordered pairs, since each smaller grid point has only a bounded number of possible successors. This includes the initial step at unit scale, with a different absolute constant. The last step has only a bounded number of possibilities at scale comparable to $s$.

By (1) and the elementary maximum bound from summing $p$-th moments, the cost above the axial term for the worst pair at scale $r$ has positive part bounded in $L^p$ by
$$
 C_p (1+s/r)^{5/(3p)} r^{1/3}.
$$
Summing over the scales gives (2) when $p>5$. We used only the triangle inequality and horizontal monotonicity of the **chosen endpoints**. Individual realizing paths may backtrack.

## 2. A confinement estimate from two exterior targets

Let $u=(0,0)$ and $v=(s,b)$, $|b|\le D s^{2/3}$. Fix a positive longitudinal buffer fraction $\kappa\le1/2$. For $R_0(D)\le R\le s^{1/3}$ put $m=\lceil R s^{2/3}\rceil$. With probability at least $1-C_{p,D,\kappa} R^{-p}$, the unrestricted infimum is achieved by a path inside
$$
 [-\kappa s,(1+\kappa)s]\times[-m,m]. \tag{3}
$$
The estimate is valid for any prescribed polynomial power.

For a first exit in the horizontal direction, use the lines $x=-\lfloor\kappa s\rfloor$ and $x=s+\lfloor\kappa s\rfloor$. For large $s$ and any $z$ on these lines with $|z_2|\le m$, the sum of the time norms to $u,v$ exceeds $\mu s$ by at least $c_\kappa s$, by reflection symmetry and convexity. The point tails and a union bound over $O(s)$ sites make the probability of such a route competing with $T(u,v)$ smaller than any power of $s^{-1}$.

On each of the lines $y=\pm m$ put two targets $a=(-2s,y)$ and $d=(3s,y)$. For every $z$ on the line within the horizontal range of (3),
$$
 T(u,z)+T(z,v)\ge T(u,d)+T(a,v)-T(z,d)-T(a,z).
$$
The first two terms have sum of time norms at least $6\mu s+cR^2s^{1/3}$ by the lower quadratic bound, using just the displacement from $u$ to $d$ for the excess. Their combined negative error has norm at most $C_p s^{1/3}$ by the point tails. The subtracted terms together are at most $5\mu s$ plus an error with the **same moment order uniformly over the entire line segment**, by (2). The point $v$ has cost at most $\mu s$ plus an error of that order by (1). Markov's inequality at any desired moment gives the claim, increasing $R_0$ if necessary.

On the good event every route leaving the box costs strictly more than the infimum, with a positive margin from the finite set of boundary tests. An infimizing sequence then eventually stays in the box, where a simple minimizing path exists. This avoids any assumption of uniqueness or a separate infinite-volume existence argument.

## 3. Fixed narrow buffers

For the same $u,v$ and fixed $\delta>0$ let $T_\delta$ be the time restricted to
$$
 [-\delta s,(1+\delta)s]\times
 [\min(0,b)-\delta s^{2/3},\ \max(0,b)+\delta s^{2/3}].
$$
Then for every finite $p$,
$$
 \|(T_\delta-\mu s)_+\|_p\le C_{p,D,\delta}s^{1/3}. \tag{4}
$$
The point is that the buffer in (4) may be arbitrarily small on the natural transverse scale.

Subdivide the straight chord into $j$ equal parts and round the intervening points to nearest lattice sites. Take $j$ dyadic from a sufficiently large fixed $j_0$ to $s^{1/4}$. At large $s$ each horizontal increment $l$ lies between $s/(2j)$ and $2s/j$, with vertical change at most $C_D l^{2/3}$. Use (3) on each part with $\kappa=1/2$ and $R=c_\delta j^{2/3}$ for a sufficiently small fixed $c_\delta>0$. For large $s$ this is at most $l^{1/3}$, and the lower requirement holds by the choice of $j_0$. The small boxes fit in the stated rectangle, since the horizontal buffer used is at most $s/j$ and the vertical radius at most $2^{2/3}c_\delta s^{2/3}+1$. Thus, except on an event of probability $C_B j^{-B}$ for any fixed $B$, the sum of the unrestricted part times is an admissible upper bound. Its excess in positive part has $L^{2p}$ norm at most $C_p j^{2/3}s^{1/3}$ by (1).

Use the first successful dyadic subdivision. Beyond the first trial, the previous failure gives an additional factor at most $C_B(j/2)^{-B/(2p)}$ in the $L^p$ estimate by Hölder's inequality. Sum with $B$ large. If even the last trial fails, use a coordinate path of cost $O(s)$ in $L^{2p}$. This event has probability $O_B(s^{-B/4})$, enough for the same bound. Bounded $s$ can be absorbed in the constant. This proves (4).

## 4. Transfers in a rectangle, including the extreme rows

Let $s$ be the length of a rectangle of half-width $h$, with
$$
 c s^{2/3}\le h\le D s^{2/3}
$$
for fixed positive constants. Let $U$ be the maximum, over the two independently chosen endpoint rows at the left and right sides, of their rectangle passage time. Paths are confined to the rectangle and **may not use vertical edges on its two end columns**. For $s\ge2$,
$$
 \|(U-\mu s)_+\|_p\le C_{p,c,D}s^{1/3}. \tag{5}
$$

We connect every left site $(0,y)$ to the same midpoint $(\lfloor s/2\rfloor,0)$. For large $s$ take a power of two $r_0$ between $s/16$ and $s/8$. At column $r$ for dyadic $1\le r\le r_0$, use as target the row $d_r\lfloor y/d_r\rfloor$ clipped to the integer interval
$$
 [-h+\lceil\beta r^{2/3}\rceil,\ h-\lceil\beta r^{2/3}\rceil],
 \qquad 0<\beta<\min(c/4,1/4).
$$
At column one first take the horizontal step and then adjust the row inside the column. This has bounded length. Between $r$ and $2r$ the row changes by at most $C r^{2/3}$, both ends have margin at least $\beta r^{2/3}$ and there is longitudinal space on either side. The final join to the midpoint has length comparable to $s$ and both ends again have margins of fixed positive fractions on the respective scales. Use (4) with a sufficiently small fixed buffer so that all joins stay inside and strictly away from both end columns.

At scale $r$ there are at most $C(1+s/r)^{2/3}$ pairs of sites, since rows change only by order $r^{2/3}$ and the grid is clipped only at the two ends. As in (2), take the maximum bound and sum over dyadic scales, now using $p>2$. The positive excess over the axial cost for the worst left start is $O(s^{1/3})$ in each fixed moment norm. The right half works in reverse with the same midpoint. This proves (5). For bounded lengths at least two an interior column suffices for shifting rows.

We will also use a uniform **lower** estimate. Let $X$ be the minimum cost of a path between the end columns, with free endpoint rows. Vertical edges on the end columns may be omitted without affecting the minimum. Then
$$
 \|(\mu s-X)_+\|_p\le C_{p,D}s^{1/3}. \tag{6}
$$
This only needs $h\le D s^{2/3}$. Extend the left and right ends of a crossing to $(-s,0)$ and $(2s,0)$ by unrestricted paths. The combined extension cost is at most $2\mu s$ plus a uniform $O(s^{1/3})$ error in moment norm by (2). The unrestricted time between the two outer points is at least $3\mu s$ up to the same error by the point tails. Subtraction gives (6).
