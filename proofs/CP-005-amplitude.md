# R-021 · Stability at every finite wave amplitude

**DERIVED · Q-013.** For each finite amplitude $A>0$, the equilateral geometry with the circulating internal field of [M-003](../models/M-003.md) is a strict local energy minimum at its internal angular momentum, modulo spatial rotation and internal phase. It is orbitally Lyapunov stable under all sufficiently small centered perturbations, including ones that change the momentum. Each coordinate that displaces the outer centroid couples to a shear of the triangle in a positive-definite two-dimensional Hessian block.

## Energy at fixed internal angular momentum

Let $x_i,u_i\in\mathbb R^2$, $1\leq i\leq4$, be centered spatial positions and centered internal field values. Their velocities are centered as well. Let $I=\sum_i|x_i|^2$, let $W$ be half the hull perimeter as in [DEF-005](../models/M-002.md), and put $V=I/2-(2/\sqrt3)W$. The conservative model uses

$$
\mathcal H=\tfrac12\|\dot x\|^2+V(x)+\tfrac12\|\dot u\|^2
+\tfrac12\sum_{i<j}(1+|x_i-x_j|^2)|u_i-u_j|^2.
$$

Write $L(x)$ for the scalar graph Laplacian with these six edge weights, so the last sum without its factor $1/2$ is $\langle u,Lu\rangle$ with $L$ applied to each component. Let $J$ be counterclockwise rotation by $\pi/2$. The internal angular momentum $j=\langle Ju,\dot u\rangle$ is conserved because $\ddot u=-Lu$ and the symmetric operator $L$ commutes with $J$. Write $\lambda(x)$ for the lowest eigenvalue of $L$ on the three-dimensional scalar label subspace orthogonal to $(1,1,1,1)$. All weights are positive, so $\lambda>0$.

Set $n_i=(\cos\theta_i,\sin\theta_i)$ with $\theta_i=2\pi(i-1)/3$ for $1\leq i\leq3$. The orbit has $x_i=r n_i$, $x_4=0$, with

$$
r=\frac{3}{3+4A^2},\qquad e=(1,1,1,-3)/\sqrt{12},\qquad
u_i(s)=A e_i(\cos\omega s,\sin\omega s),\qquad
\omega=2\sqrt{1+r^2},\qquad j=A^2\omega .
$$

The centered scalar eigenspaces at this geometry are the span of $e$, with eigenvalue $4+4r^2=\omega^2$, and the plane $S=\{z:z_4=0,\ \sum_{i=1}^3 z_i=0\}$, with eigenvalue $4+10r^2$. These follow from the three outer weights $1+3r^2$ and the three spoke weights $1+r^2$. For each $r>0$ the first eigenvalue is simple and smooth near this orbit, by the implicit function theorem for a simple root of the characteristic polynomial. At the proposed solution the internal equation is therefore satisfied. The spatial force on each outer label is $[1-r-(4/3)A^2r]n_i=0$, since only the spokes have nonzero field differences and their squared differences are $4A^2/3$. The central force vanishes by symmetry.

For given $j>0$ one has $u\ne0$. Completing the kinetic square in $\dot u$, using the Rayleigh bound for $L$, then minimizing over $\|u\|^2$ gives

$$
\mathcal H\ \geq\ f_j(x):=V(x)+j\sqrt{\lambda(x)}.
$$

Equality requires $\dot x=0$, $\dot u=jJu/\|u\|^2$, both label components of $u$ in the lowest eigenspace, and $\|u\|^2=j/\sqrt\lambda$. All conditions hold on the orbit.

## The Hessian in all centered spatial directions

Every centered variation is of the form $v_i=h+rM n_i$ for the three outer labels and $v_4=-3h$. The outer triangle affinely spans the plane. Decompose the real matrix as $M=\alpha\,\mathrm{Id}+\beta J+T$, where $T=\left(\begin{smallmatrix}c&d\\ d&-c\end{smallmatrix}\right)$, and set $H=(c,-d)$. In particular $n_i^\top T n_i=H\cdot n_i$, since $2\theta_i=-\theta_i$ modulo $2\pi$. The sums $\sum n_i=0$ and $\sum n_i n_i^\top=(3/2)\mathrm{Id}$ give

$$
\|v\|^2=12|h|^2+3r^2(\alpha^2+\beta^2+|H|^2),\qquad
D^2V[v,v]=\|v\|^2-3r\beta^2-\tfrac32r|H|^2.
$$

Indeed, the fourth label remains interior near this state. For an outer edge in direction $(\cos\phi,\sin\phi)$ the second derivative of its length is $\sqrt3 r(\beta+d\cos2\phi-c\sin2\phi)^2$. The edge weight in $V$ is $-1/\sqrt3$. Summing over the three edge directions gives the displayed formula, as in [R-006](CP-002.md#r-006--local-attraction-and-its-scope).

Differentiate $L$ along the line $x+\epsilon v$, denoting the derivatives at zero by primes. The simple eigenvalue formula in this case is

$$
\lambda'=e^\top L'e,\qquad
\lambda''=e^\top L''e-\frac{2}{6r^2}\|P_S L'e\|^2 .
$$

To see this, differentiate $Le=\lambda e$ with a locally normalized eigenvector. Its derivative is orthogonal to $e$ and equals $-P_S L'e/(6r^2)$ because the eigenvalue gap on $S$ is $6r^2$. Differentiating $e^\top L'e$ gives the formula.

Only the spokes contribute to $L'e$ and $e^\top L''e$, as the three outer entries of $e$ coincide. The first derivative of the $i$th spoke weight is $2r n_i\cdot(4h+rM n_i)$ and the second is $2|4h+rM n_i|^2$. The spoke difference of $e$ is $2/\sqrt3$. Subtracting the mean of the three outer entries in $L'e$ gives

$$
(P_SL'e)_i=\tfrac4{\sqrt3}r(4h+rH)\cdot n_i\quad(i\leq3),\qquad
\|P_SL'e\|^2=8r^2|4h+rH|^2.
$$

It follows that

$$
\lambda'=8r^2\alpha,\qquad
\lambda''=128|h|^2+8r^2(\alpha^2+\beta^2+|H|^2)
-\tfrac83|4h+rH|^2.
$$

Since $DV[v]=(3r^2-3r)\alpha$ and $j/(2\sqrt\lambda)=A^2/2$, the relation $(3+4A^2)r=3$ gives $Df_j=0$. In the second derivative

$$
D^2 f_j[v,v]=D^2V[v,v]+\tfrac{A^2}2\lambda''
-\frac{A^2}{4\lambda}(\lambda')^2,
$$

substitute $A^2=3(1-r)/(4r)$ and $\lambda=4(1+r^2)$. Collecting terms yields

$$
D^2f_j[v,v]=
\frac{3r(1+r^3)}{1+r^2}\alpha^2
+(32/r-20)|h|^2-8(1-r)h\cdot H
+r(r+1/2)|H|^2 .
$$

The missing $\beta$ direction is spatial rotation. The radial coefficient is positive. For each of the two coordinate pairs $(h_k,H_k)$ the diagonal entries are $32/r-20$ and $r(r+1/2)$, with off-diagonal entry $-4(1-r)$. For $0<r\leq1$ the first entry is positive and the determinant is

$$
(32-20r)(r+1/2)-16(1-r)^2=18r(3-2r)>0 .
$$

Thus every spatial direction normal to rotations has strictly positive second variation at every finite $A>0$. At $r=1$ the expression recovers the uncoupled geometric Hessian at zero amplitude. As $A\to\infty$, $r\to0$ and the scalar graph eigenvalue gap closes. The proof gives stability separately at each finite amplitude.

## Consequence for the motion

Spatial rotation preserves $f_j$, so the transverse Hessian and Taylor's theorem give a strict minimum modulo this compact rotation orbit. At any point of that orbit the equality conditions for $\mathcal H\geq f_j$ give exactly $u=eU$ with $|U|=A$ and $\dot u=\omega Ju$. These fields differ only by internal phase. It follows that $\mathcal H$ has a strict local minimum on the fixed-$j$ set modulo the two rotations. A sufficiently small closed tube in centered phase space lies in the smooth, collision-free triangle chamber. On the fixed-momentum part of its compact boundary the energy strictly exceeds the orbit value. Conservation of energy and momentum traps all sufficiently close initial data on that level inside the tube for all time. This proves orbital Lyapunov stability.

In fact the initial momentum can vary. Write $H_0,j_0$ for the energy and momentum on the orbit. The continuous pair $(\mathcal H,j)$ takes no boundary point of this tube to $(H_0,j_0)$, by the strict minimum on the $j_0$ level. Its image of the boundary is compact, so it misses a whole neighborhood of $(H_0,j_0)$. Every initial condition sufficiently close to the orbit lies inside the tube and has its pair of integrals in that neighborhood. Conservation prevents any such trajectory from reaching the boundary. This proves the unrestricted centered perturbation statement for each finite amplitude. The distance controlled is distance to the orbit, which allows the phase of a perturbed wave to drift.
