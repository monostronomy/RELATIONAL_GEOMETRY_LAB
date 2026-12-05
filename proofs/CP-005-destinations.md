# R-023 · Where the two downhill branches go

**DERIVED · Q-015.** At the crossing $t_*$, the two branches of the unstable manifold of the optimal kite converge to different global minimizers of $E_{t_*}$. The branch that initially increases the lower site's fraction of the vertical diagonal reaches the square in the limit. The other converges to the equilateral triangle with that lower site at its center. This concerns the Euclidean gradient flow with the scale free to evolve. [Barrier and diagonal fractions](CP-004.md) · [Unstable mode](CP-005-kite.md) · [Flow on distinct sites](CP-005-flow.md)

## The diagonal fraction separates the branches

Center the optimal kite and orient its bisected diagonal horizontally. Reflection in the vertical axis combined with the swap of the horizontal labels fixes the configuration and commutes with the gradient flow. In the full centered space rotation is neutral, and the reflection acts as the identity on the one-dimensional unstable eigenspace (R-013). The strong unstable manifold theorem describes trajectories approaching this particular stationary point exponentially in backward time. Locally they form a unique graph over its unstable eigenspace, including in the presence of a center direction. The reflection preserves this graph because it commutes with the flow. Its orthogonal action fixes the projection of each point onto the unstable eigenspace. Each graph point is uniquely determined by its projection, so both branches are reflection-symmetric. The flow is smooth near the strict convex kite. Starting at a finite point on either branch, R-015 gives a unique forward continuation, including through hull contacts. [Teschl, *Ordinary Differential Equations and Dynamical Systems*, Section 9.2, Theorems 9.3 and 9.4, pp. 257-259](https://faculty.sites.iastate.edu/shansen/files/inline-files/Teschl.pdf#page=270)

Let $B$ be the common height of the horizontal pair and $Y_+>Y_-$ the heights of the two axial labels. Define

$$
v=\frac{B-Y_-}{Y_+-Y_-}.
$$

Both the axial height difference and the horizontal base length stay positive, including at a forward limit, by the separation estimate of R-015. At the saddle $v=v_*\in(0,1/2)$ of R-012. In the positive-height coordinates of R-013 one has $v=y/(x+y)$. The unstable vector has $d_xd_y<0$, hence $dv=(x\,d_y-y\,d_x)/(x+y)^2\ne0$. The two branches initially move to opposite sides of $v_*$.

At every finite point on either nonstationary branch, strict energy descent from the saddle gives $E_{t_*}<-2M_*$. The least energy at the current shape after varying scale is $-2M$, so $M>M_*$. For either $v=v_*$ or $v=1-v_*$, the four sites are strictly convex, the horizontal diagonal is bisected, and the smaller fraction on the vertical diagonal is $v_*$. R-012 proves $M\leq M_*$ there. By continuity the increasing branch stays in $(v_*,1-v_*)$ and the decreasing branch in $(-\infty,v_*)$. Their limits satisfy the same strict exclusions, since each limit has energy at most that of any fixed finite point on its branch.

Boundedness and pair separation from R-015 put each forward trajectory in a compact subset of the distinct-site domain. Its accumulation set is nonempty. The flow depends continuously on initial data, and its energy tends to a limit. The forward solution from any accumulation point therefore has that same energy for every finite time. The energy identity makes its velocity zero, so every accumulation point is stationary.

Whenever $0<v<1$, the symmetric configuration is a strict convex kite. At a stationary point its scale is optimal, and its derivatives in the two height variables vanish. If $v\ne1/2$, interchanging the heights as necessary gives the unequal-height equations of R-012. Their unique solution up to this interchange is the barrier shape at $v_*$ or $1-v_*$. If $v=1/2$, R-012 gives strict concavity of the normalized reward in the compact length coordinate, whose unique stationary point is the square. Thus the increasing branch can accumulate only at the square. For the decreasing branch it remains to classify equilibria with $v\leq0$.

## The triangular chamber has one symmetric stationary shape

In units of the base half-length, and after subtracting the base height, write the points as $(\pm1,0),(0,h),(0,z)$ with $h>z\geq0$. The fourth site lies inside the triangle or at its base midpoint. Let $\rho=b/a$ as in DEF-007. With $N=F/a$, the squared-distance sum $D$ and normalized reward $N/\sqrt D$ are given by

$$
N=2(1+\sqrt{1+h^2})+\rho(h-z+2\sqrt{1+z^2}),\qquad
D=8+3h^2-2hz+3z^2 .
$$

Stationarity requires both partial derivatives of $N/\sqrt D$ to vanish, including at $z=0$ where R-015 gives a differentiable objective. Put $G=N/D$. The two equations are $N_h=G(3h-z)$ and $N_z=G(3z-h)$. Multiply them by $h,z$ respectively, add and subtract from $N=GD$ to obtain

$$
4G=1+\frac1{\sqrt{1+h^2}}+\frac{\rho}{\sqrt{1+z^2}}.
$$

Set $p=\tan(\arctan(h)/2)$, $q=\tan(\arctan(z)/2)$ and define

$$
H(u)=\frac{2u}{1-u^2},\qquad S(u)=\frac{2u}{1+u^2},\qquad
C(u)=\frac{1-u^2}{1+u^2}.
$$

Thus $h=H(p)$ and $z=H(q)$. A stationary shape is a simultaneous zero of the rational functions $f,g$ defined by

$$
\begin{aligned}
G&=(1+C(p)+\rho C(q))/4,\quad A=3h-z,\quad B=3z-h,\\
f&=2S(p)+\rho-GA,\qquad g=\rho(2S(q)-1)-GB .
\end{aligned}
$$

Since $G>1/4$ and $A>2h$, $f=0$ implies $h<2(2+\rho)<5.3<H(5/6)$. This gives the compact search region $0\leq q<p<5/6$. The rational certificate below excludes all simultaneous zeros outside

$$
P_0=[0.57,0.58],\qquad Q_0=[0.26,0.28].
$$

Inside this box the Jacobian of $(f,g)$ in column order $p,q$ satisfies

$$
J\ \in\
\begin{pmatrix}
[-6.52,-5.82] &[1.89,2.06]\\
[2.94,3.19]&[-1.93,-1.64]
\end{pmatrix}.
$$

For the bounds, let $d(u)=4u/(1+u^2)^2$, $d_p=d(p)/4$, $d_q=\rho d(q)/4$. The four entries are

$$
\begin{pmatrix}
2S'(p)+d_p A-3G H'(p) & d_q A+G H'(q)\\
d_p B+G H'(p) & 2\rho S'(q)+d_q B-3G H'(q)
\end{pmatrix}.
$$

Substitute the endpoints by interval arithmetic, using $0.6403<\rho<0.6404$ from DEF-007, $S'(u)=2(1-u^2)/(1+u^2)^2$ decreasing, and $H'(u)=2(1+u^2)/(1-u^2)^2$ increasing. For $d$ on $[l,r]$ use $[4l/(1+r^2)^2,4r/(1+l^2)^2]$. Every matrix in the displayed enclosure is invertible because $5.82(1.64)>2.06(3.19)$. If two points in the box were zeros, the integral of the Jacobian along their joining segment would annihilate their difference. That average matrix is in the same enclosure, proving uniqueness. R-008 gives the known stationary triangle $h=\sqrt3$, $z=1/\sqrt3$, for which $(p,q)=(1/\sqrt3,2-\sqrt3)$ lies in the box. This excludes edge contact as an equilibrium as well.

The decreasing branch therefore has just one possible limiting shape. Reflection, the fixed ordering of the axial labels and the positive orientation of the base fix its placement after centering. Its equilibrium scale is unique by R-010. These same observations fix the square on the increasing branch. In either case the compact trajectory has a single accumulation point and hence converges.

## Rational exclusion certificate

Start with $[0,5/6]^2$. Discard a rectangle if its largest $p$ is at most its smallest $q$, or retain it as locally certified if it lies in $P_0\times Q_0$. Otherwise enclose $f,g$ by rational interval arithmetic in the order of their displayed formulas. On this domain $H,S$ increase and $C$ decreases, so their interval images follow from their endpoints. Discard the rectangle if either residual interval excludes zero. Bisect the longer side at its rational midpoint, choosing the $p$ side in a tie, and apply the same rule to both halves. All 633 rectangles, including internal nodes, terminate by depth 21. The standard-library test replays the full cover and the local Jacobian bounds. [Exact certificate](../tests/test_cp005_destinations.py)
