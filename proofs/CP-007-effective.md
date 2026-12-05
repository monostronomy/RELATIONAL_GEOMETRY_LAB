# R-041 · A stronger time bound from cancellation of the coordinate changes

**DERIVED · Q-030.** Fix a sufficiently small standing-wave amplitude $A>0$ in M-003. Suppose that, for some $\gamma>0$ and $\tau\geq0$, its five distinct half-return phases satisfy $\operatorname{dist}(k\cdot\sigma(A),\mathbb Z)\geq\gamma\|k\|_\infty^{-\tau}$ for every nonzero $k\in\mathbb Z^5$. There are $c,C,\delta_0>0$ depending on $A,\gamma,\tau$ such that any centered initial state within $0<\delta<\delta_0$ of the standing-wave orbit stays within $C\delta$ for
$$
 |t|\leq\exp\!\left(c\,\delta^{-1/(\tau+1)}\right).
 \tag{1}
$$
R-040 therefore gives the time $\exp(c_{A,p}\delta^{-p})$ for **every $0<p<1/6$ on one full-measure set of small amplitudes**. For example taking $\tau=6$ gives $p=1/7$. The orbit includes time phases and the independent rotations in each plane. A perturbation may start with different energy and angular momenta from the reference wave. The assertions concern sufficiently small disturbances at each fixed wave. [Phase theorem](CP-007-generic.md) · [Section, level dependence and first time estimate](CP-006-effective.md)

## One normalization step

Use the analytic symplectic section, its fixed point on a nearby joint level, and the scaled unit complex polydisk of R-036. Write the map as $F=M(\mathrm{Id}+Q)$ in the diagonal unitary basis, where $Q$ starts in degree two. On radius $r$ define the nonlinear vector norm by summing the absolute coefficient norms of **all** components:
$$
 |Q|_r=\sum_{i,\alpha}|Q_{i,\alpha}|r^{|\alpha|}.
$$
There are 18 complexified coordinates, so the initial $|Q|_1\leq \epsilon=C_0\delta$ follows from R-036 after increasing $C_0$. For substituting an inner map into a series on a polydisk, use the maximum of its component norms to check the available radius. Diagonal $M$ and $M^{-1}$ preserve both norms.

Assume normalization has made degrees below $n$ equivariant under the common phase rotation. At degree $n$, let $Q_n^u$ contain precisely the monomials that fail this equivariance and put $U=|Q_n^u|_r$, $P=|Q|_r$. The homological equation and its Hamiltonian solution from R-036 give
$$
 V=M^{-1}W\circ M,\qquad W-V=-Q_n^u,\qquad
 w=|W|_r=|V|_r\leq B(N+1)^\tau U, \qquad 2\leq n\leq N.
 \tag{2}
$$
Coefficientwise inversion gives this inequality also for the sum norm. The denominator estimate on nearby levels holds whenever $C_A\delta(N+1)^{\tau+1}\leq\gamma/2$.

Write $\Phi_X^t$ for the time-$t$ flow of the Hamiltonian vector field $X$. After conjugation by $\Phi_W^1$, factoring out the same $M$ gives
$$
 \mathrm{Id}+Q_{\rm new}=\Phi_{-V}^1\circ(\mathrm{Id}+Q)\circ\Phi_W^1.
$$
We claim that for $P,w\leq h/10$ and $r>8h$,
$$
 Q_{\rm new}=Q-Q_n^u+E,\qquad |E|_{r-8h}\leq CwP/h .
 \tag{3}
$$
All constants below are independent of the step and cutoff. In the scalar absolute coefficient norm, composing into maps with maximum component norm at most $r-h$ costs one factor $1/h$ for one differentiation. In particular $|DG(Y)Z|\leq |G|_r |Z|/h$ there, using $d(r-h)^{d-1}\leq r^d/h$ for each degree $d$ and summing components. The same estimate applied along a line segment controls substitution differences. As in R-036, the integral equation for each flow on radius $r-2h$ gives displacement norm at most $w$ for $0\leq t\leq1$, also for the negative flow. The contraction estimate in the sum norm uses the preceding derivative bound.

First omit $Q$ between the flows and put $Y_t=\Phi_W^t$. Differentiate their composition, using invariance of $V$ under its own flow:
$$
 \frac{d}{dt}\big(\Phi_{-V}^t\circ Y_t\big)
 =D\Phi_{-V}^t(Y_t)\,(W-V)(Y_t).
$$
On radius $r-8h$, $(W-V)(Y_t)$ differs from $W-V$ by at most $C U w/h$. The derivative of the displacement $\Phi_{-V}^t-\mathrm{Id}$ applied there costs at most $Cw/h$, and $|(W-V)(Y_t)|\leq U$. Integrating therefore gives $\mathrm{Id}+W-V$ with error at most $CwU/h$. This estimate uses the difference of the two generators before taking absolute values.

Reinsert $Q$, set $Y=Y_1$ and $B_-=\Phi_{-V}^1-\mathrm{Id}$. The additional change is
$$
 Q(Y)+B_-(Y+Q(Y))-B_-(Y).
$$
Here $Q(Y)-Q$ is bounded by $C P w/h$, and the difference of the two $B_-$ evaluations by $C w P/h$. All evaluation points stay at least $h$ inside the domains just used, since each displacement has norm at most $w$ or $P$. Using $U\leq P$ proves (3). Products involving $W$ and $Q$ start in degree $n+1$ and products of two degree-$n$ fields from flow composition start in degree $2n-1\geq n+1$. Thus the previously normalized lower terms stay fixed.

## Summing the removed coefficients

In the sum norm, deleting the chosen monomials gives the exact identity $|Q-Q_n^u|_r=P-U$. In particular (2)-(3) yield
$$
 |Q_{\rm new}|_{r-8h}
 \leq P-U+C B (N+1)^\tau P U/h .
 \tag{4}
$$
Choose $N=\lfloor\kappa\delta^{-1/(\tau+1)}\rfloor$ and $h=1/[20(N+1)]$. For fixed $A,\gamma,\tau$, the quantity $\delta(N+1)^{\tau+1}$ can be made uniformly as small as required for all sufficiently small $\delta$ by choosing $\kappa$ small. This secures the nearby-level divisor condition and ensures that for $P\leq\epsilon$ both $P,w\leq h/10$ and the coefficient of $U$ in the last error term of (4) is at most $1/2$. Induction now gives $P_{\rm next}\leq P-U/2$ at the successive radii. The sum of all the $U$ encountered is at most $2\epsilon$. Radius after all steps remains above $3/5$.

The canonical changes and their inverses move points on an interior polydisk by at most $\sum w\leq 2B(N+1)^\tau\epsilon=O(\delta^{1/(\tau+1)})$ in the scaled coordinates. For small $\delta$ their partial compositions starting on radius $1/3$ therefore stay inside their available domains. The normalized map has uniform analytic bounds and is common-phase equivariant through degree $N$. As in R-036, exact symplecticity implies its total positive quadratic action changes only from degree $N+2$. The bounded coefficient norm on radius $1/2$ gives action drift at most $C2^{-N}$ per iterate on radius $1/4$. The scaled initial condition has Euclidean norm at most $1/8$ after the coordinate changes. A first exit from radius $1/4$ requires a fixed positive change of the action, so at least $c'2^N$ iterates remain inside. The inverse map satisfies the same hypotheses with the phases negated. Return-time bounds and smooth dependence on the intervening trajectories give (1) in the full centered phase space, exactly as in R-036.

At an amplitude covered by R-040, take $\tau=1/p-1>5$. This gives the stated almost-everywhere estimate. Neither proof supplies a general all-time bound, numerical values for its constants, or the endpoint $p=1/6$.
