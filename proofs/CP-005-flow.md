# R-015 · Descent through changes of hull

**DERIVED · Q-009.** Fix the mixture parameter $0\leq t\leq1$ of [DEF-006](../models/M-002.md). For any four initially distinct planar labels, the ordinary gradient descent of $E_t$ has a unique forward solution for all times $s\geq0$. A site can enter or leave the hull during this solution. At such a contact all labels have a uniquely determined velocity. With $k=(1+\sqrt3)^{-1}$, every pair satisfies

$$
d_{ij}(s)\ \geq\ e^{-s}d_{ij}(0)+2tk(1-e^{-s}).
\tag{1}
$$

Thus a finite-time collision cannot occur. For $t>0$, every pair has limiting inferior distance at least $2tk$. Initially coincident data require a separate interpretation, as CE-003 shows.

## The gradient at a change of hull

Use the ordinary product Euclidean metric of M-002. Write $x_i$ for a site measured from the centroid, $F_t=\alpha W+bS$, $\alpha=2(1-t)/\sqrt3$, $b=tk$, and $E_t=I/2-F_t$. Translation invariance gives $\sum_i\nabla_i F_t=0$, so the gradient field on centered configurations is $\dot x=-x+\nabla F_t(x)$. For $n_\theta=(\cos\theta,\sin\theta)$ let $R_\theta$ be the largest minus the smallest of the four projections $n_\theta\cdot x_i$. The normalized width is

$$
W(x)=\tfrac12\int_0^\pi R_\theta(x)\,d\theta.
\tag{2}
$$

For a polygon the sum of the absolute projections of its boundary edges is twice $R_\theta$, by following the two boundary chains between projection extrema. A vector of length $L$ has integrated absolute projection $2L$ on this angle interval. This proves (2) for half the perimeter. For a segment the integral of its projection length is twice its length, and a singleton gives zero. Equation (2) also proves convexity, since each range is the sum of two maxima of linear functions. This is the planar Cauchy projection formula. **SRC-011 · SOURCE.** [Tsukerman and Veomett, *A Simple Proof of Cauchy's Surface Area Formula*](https://arxiv.org/abs/1604.05815)

Suppose all six distances are positive. Each pair ties in projection in only one unoriented direction. At every other angle let $g_\theta(x)$ have blocks $+n_\theta$ and $-n_\theta$ at the unique maximum and minimum labels, and zero elsewhere. At each such angle small perturbations preserve both extrema. The range change then equals $g_\theta(x)\cdot h$ exactly. For all angles the error divided by $\|h\|$ is uniformly bounded, since both the range and its selected linear form are Lipschitz with constant at most $2$. Dominated convergence as $h\to0$ gives the derivative $\nabla W(x)=\tfrac12\int_0^\pi g_\theta(x)\,d\theta$. Values at tied angles have no effect.

To bound changes in this gradient, compare configurations $x,y$ whose pair distances are at least $\delta>0$. For any pair put $u=x_i-x_j$, $v=y_i-y_j$ and let $\gamma\in[0,\pi]$ be their angle. The directions in $[0,\pi)$ on which their projections have opposite signs have total length $\gamma$. Writing hats for unit vectors gives

$$
\gamma\leq\tfrac\pi2|\hat u-\hat v|
\leq\pi|u-v|/\delta
\leq\pi\sqrt2\,\|x-y\|/\delta.
$$

The first inequality is the chord bound $2\sin(\gamma/2)\geq2\gamma/\pi$. Outside the union of these six exceptional sets and their endpoints the full order of the projections agrees. Inside the union $\|g_\theta(x)-g_\theta(y)\|\leq2\sqrt2$. Consequently $\|\nabla W(x)-\nabla W(y)\|\leq12\pi\|x-y\|/\delta$. This proves local Lipschitz continuity of the gradient, including when distinct labels are collinear. The six distances in $S$ are smooth on the same open set.

Second derivatives can jump there. Take $A=(-1,0)$, $B=(1,0)$, $C=(0,1)$ and $D=(0,z)$ for small $|z|$, subtracting their common centroid if desired. The width is $1+\sqrt2$ for $z\geq0$ and $\sqrt{1+z^2}+\sqrt2$ for $z<0$. At $t=0$ an actual solution crosses this contact. At $z=0$, reflection symmetry keeps $A,B$ at equal heights. The difference in vertical velocity between $D$ and $A$ is $1/\sqrt6$: the inertia term cancels, $\nabla_D W=0$, and the edge $AC$ contributes $-1/(2\sqrt2)$ to the vertical component of $\nabla_A W$. The locally unique solution through this state has $D$ on opposite sides of $AB$ immediately before and after contact.

## Pair separation and global existence

Fix labels $i,j$. The function $H=F_t-bd_{ij}$ is convex, since it is a nonnegative combination of width and the five remaining distances. It is invariant under the transposition $P$ of these two labels. On distinct configurations $\nabla H(Px)=P\nabla H(x)$. Adding the two supporting-plane inequalities for $H$ at $x,Px$ gives

$$
0\leq(\nabla H(x)-P\nabla H(x))\cdot(x-Px)
=2(\nabla_iH-\nabla_jH)\cdot(x_i-x_j).
$$

The two gradients of $bd_{ij}$ differ by $2b(x_i-x_j)/d_{ij}$. Differentiation of the distance along the field gives $\dot d_{ij}\geq-d_{ij}+2b$. Integration gives (1) on the entire interval of existence.

The locally Lipschitz field gives a unique local solution by the ordinary ODE existence and uniqueness theorem. Its forcing $\nabla F_t$ is uniformly bounded on distinct configurations, by the integral for $\nabla W$ and the six unit-vector distance gradients. Variation of constants for $\dot x=-x+\nabla F_t(x)$ therefore bounds $\|x(s)\|$. At a finite maximal time, (1) would keep every pair distance bounded below by a positive constant. The trajectory would then stay in a compact subset of the open domain, where the ODE continuation theorem extends it. This proves global forward existence. The chain rule gives $dE_t/ds=-\|\dot x\|^2$ throughout. At $t=0$ the finite-time qualification matters: for four distinct collinear sites with centered coordinates $-L,-q,q,L$, $0<q<L$, the two inner sites receive zero width force. Their distance equals $2qe^{-s}$, since the order stays fixed by (1) and collinearity is preserved by reflection symmetry and uniqueness.

## CE-003 · Nonunique departures from a full collision

**ASSUMPTION for this counterexample.** At a coincidence consider the differential inclusion $\dot x\in-x+\partial F_t(x)$, where $g\in\partial F_t(x)$ means $F_t(z)\geq F_t(x)+g\cdot(z-x)$ for all centered $z$. This extra convention agrees with classical descent at every distinct state.

**COUNTEREXAMPLE.** Let $y$ be either the centered equilateral triangle of circumradius one with its central fourth site, or the centered square at its optimal radius $r_t$ from [R-008](CP-002.md#r-008--a-stable-triangle-can-lose-the-energy-comparison). Both satisfy $\nabla F_t(y)=y$. For the triangle this is the calibration of DEF-006. For the square, reflections fixing each vertex make its gradient radial, quarter turns make the radial multipliers equal, and stationarity in scale fixes the multiplier to one. Homogeneity gives $\nabla F_t(cy)=y$ for $c>0$ and $F_t(y)=\|y\|^2$. Convexity at $y$ now implies $F_t(z)\geq y\cdot z$, so $y\in\partial F_t(0)$.

Starting from all four sites at zero, each choice gives the solution $x(s)=(1-e^{-s})y$. For $s>0$ these solve classical descent and have energy $-\|y\|^2(1-e^{-2s})/2$. Their outgoing shapes differ even up to rigid motions, scaling and relabeling. Also $0\in\partial F_t(0)$ because $F_t\geq0$, so a stationary solution is allowed. The inclusion alone therefore leaves the outgoing evolution undetermined at this initial collision. Selecting a law for initially coincident labels remains a modeling choice.
