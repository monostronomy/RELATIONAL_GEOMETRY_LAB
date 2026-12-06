# R-041A · The energy needed for the center site to reach an edge

**DERIVED · M-003, Q-031.** Start with three noncollinear outer labels and label four strictly inside their triangle. The least full Hamiltonian energy at first contact with the boundary of this configuration set is $-64/45$, or **$7/90$ above the resting triangle**. Below this threshold the solution exists for all positive and negative model times and the same label stays inside. At threshold there is a solution that touches an edge and returns to the interior. At each higher energy there is a solution that crosses an edge. The statements allow arbitrary centered velocities and internal fields, with either angular momentum free. [Hamiltonian and units](../models/M-003.md) · [Resting minimizer](CP-002.md)

## An identity that measures changes of shape

Use the centered product Euclidean metric of DEF-008. Let $G=(x_1+x_2+x_3)/3$, let $E_o$ be the three outer edges, and let $E$ be all six pairs. Put $d_{ij}=|x_i-x_j|$. As long as label four is in the closed triangle, its hull has half-perimeter $W=\tfrac12\sum_{E_o}d_{ij}$, including the segment convention at collinearity. The centered inertia is $\tfrac13\sum_{E_o}d_{ij}^2+\tfrac34|x_4-G|^2$, by subtracting the outer centroid and expanding. Completing three squares in the spatial potential $V$ gives
$$
 V+\tfrac32=\tfrac16\sum_{E_o}(d_{ij}-\sqrt3)^2+\tfrac38|x_4-G|^2. \tag{1}
$$
The other terms of the Hamiltonian $\mathcal H$ are nonnegative. The geometry, kinetic energy and field energy all share the conserved excess $\mathcal H+3/2$.

## Minimizing on the entire boundary

Write $P=\sum_{E_o}d_{ij}$ and $D=\sum_E d_{ij}^2=4I$. A configuration scaled by $\lambda>0$ has $V(\lambda x)=\lambda^2D/8-\lambda P/\sqrt3$. For $D>0$ its least value in scale is $-2P^2/(3D)$ at $\lambda=4P/(\sqrt3D)$.

At a nondegenerate first contact put the two endpoints of the contacted side at $(\pm1,0)$ by a similarity. The apex is $p=(z,h)$ and the fourth site is $(w,0)$ with $|w|\le1$. At a collinear limit the fourth site still belongs to the convex hull of the outer three, by compactness of its barycentric coordinates. Use two extreme outer labels as the endpoints if they are distinct. This includes repeated labels, and complete collapse has $V=0$. With $e=(1,0)$, direct expansion gives
$$
\begin{aligned}
 P&=2+|p+e|+|p-e|,\\
 D&=5+3w^2+\tfrac{3-w}{2}|p+e|^2+\tfrac{3+w}{2}|p-e|^2.
\end{aligned}
$$
Weighted Cauchy-Schwarz on these three terms yields
$$
 P^2/D\le f(w^2),\qquad f(v)=\frac4{5+3v}+\frac{12}{9-v}.
$$
Both summands are convex on $[0,1]$, and $f(0)=32/15>2=f(1)$. The convex chord bound gives strict inequality with $32/15$ for $v>0$. At $w=0$, equality requires $|p+e|=|p-e|=5/3$ by proportionality in Cauchy-Schwarz, hence $z=0$, $h=\pm4/3$. Direct substitution gives $D=40/3$ and $P=16/3$. After centering, the minimizing scale is $8/(5\sqrt3)$. This is the unique boundary shape and scale up to orthogonal transformations and outer permutations. At minimum Hamiltonian energy the velocities vanish and every internal difference vanishes, so centering forces $u=0$. Thus the full boundary minimum is $-64/45$. The argument adapts the weighted perimeter method of R-011 to the pure width potential used by M-003. [Earlier calculation at a different mixture](CP-004.md#r-011--the-least-cost-at-the-triangle-boundary)

Below this boundary energy, (1) bounds all outer lengths and $|x_4-G|$. Centering then bounds all positions. The kinetic and graph terms bound both velocities and the centered field since $\sum_E|u_i-u_j|^2=4\|u\|^2$. A sequence tending to the chamber boundary would have a convergent subsequence there with energy below its minimum. The trajectory therefore stays in a compact subset of the smooth chamber, and the ODE continuation theorem extends it in both directions.

## Does a trajectory actually reach the minimizing shape?

Release the minimizing shape from rest with $u=0$ and the apex above a horizontal base. Reflection keeps the endpoints at the same height and puts the fourth site on the perpendicular bisector. Let $y$ be its height above the base. At contact the width gradient on label four is zero, and the force from the apex edge on either base endpoint has vertical component $-4/(5\sqrt3)$ in the width reward gradient. The inertia forces cancel in the relative acceleration since the heights agree. Thus $y(0)=y'(0)=0$ and $y''(0)=4/(5\sqrt3)>0$. All sites are distinct. R-015 gives a locally Lipschitz width gradient through this hull change, so the Hamiltonian equations have a unique local solution and Taylor expansion puts the fourth site inside on both sides of contact. At the minimum all contact velocities vanish, so the equality cases give this same tangency up to symmetry. [Width gradient at contact](CP-005-flow.md#the-gradient-at-a-change-of-hull)

At the same shape, instead give the fourth site a downward relative velocity $v>0$ with respect to all three outer sites. Center the four velocities by subtracting their common mean. The kinetic energy is $3v^2/8$, covering every strictly positive addition to the threshold. The signed height has nonzero negative derivative, giving a transverse crossing. These examples establish sharpness for data free to vary on the energy level.

**Scope.** This is an all-time statement about the hull and the budget for shape distortion. Phase, polarization and redistribution of energy among the modes require separate estimates. The energy argument uses the classical restriction of configurations to the potential sublevel set accessible at a given total energy. The specific threshold and equality dynamics above depend on M-003. [Classical Hill regions, Section 2.2.3](https://ross.aoe.vt.edu/papers/fitzgerald-2023-thesis.pdf#page=40) · [Specified-wave estimates](CP-007A-wave.md)
