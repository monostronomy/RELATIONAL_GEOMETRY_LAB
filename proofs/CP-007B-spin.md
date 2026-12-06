# R-041E · How a small spatial spin limits tracking

**DERIVED · Q-031.** In the standing wave of M-003 at amplitude $A=1/50$, choose a starting phase, perturb the initial state by ordinary centered phase-space distance $\delta$, and compare at the same elapsed time in fixed spatial coordinates. At time **99.99** some starting phase admits arbitrarily small disturbances for which the error exceeds $100\delta$. In particular these include disturbances of size below $10^{-6}$. The obstruction is a slow rotation of the whole triangle. The guarantee for every such disturbance through time **99.9** comes from R-041D. [Lower bound and conventions](CP-007B-tracking.md) · [Specified wave](CP-007A-wave.md)

## The two-dimensional rotation equation

Let $X$ be the centered radius-one triangle with its fourth site at zero. The unit vector $n=JX/\sqrt3$ gives the spatial direction of an infinitesimal rotation, where $J$ rotates vectors by $\pi/2$. Write $r(s)>0$ for the periodic reference radius. In the invariant rotating equilateral family the spatial angular momentum is $3r^2\dot\theta$, and the radial centrifugal term is quadratic in the spin. Thus a first-order spatial angle perturbation leaves the radial and internal variables unchanged. Its position coordinate $z$ along $n$ is $\sqrt3r\,\Delta\theta$. Conservation of the linearized angular momentum gives
$$
 r z'-r' z=\text{constant}.
$$
Consequently the scalar variational equation is $z''=(r''/r)z$, and its ordinary phase-space norm is exactly $\sqrt{z^2+(z')^2}$. This invariant block is available at the specified amplitude by direct substitution in the full equations. [Angular equations and symmetries, R-025](CP-005-floquet.md#the-three-neutral-blocks)

For a start $s$ and elapsed time $t>0$, denote the transfer matrix of this equation by $F(s,t)$. Let subscripts $0,1$ denote evaluation at $s,s+t$ respectively. Put
$$
 I=\int_s^{s+t}r(v)^{-2}\,dv,\qquad
 k=(r,r'),\quad a=|k|,\quad g=(0,1/r),\qquad j=\frac{r'}{r a^2}.
$$
The determinant of $(k,g)$ is one. The solutions $r$ and $r(v)\int_s^v r^{-2}$ show that $Fk_0=k_1$ and $Fg_0=I k_1+g_1$. In the positively oriented orthonormal frame with first vector $k/a$, the second vector is $a(g-jk)$. In these endpoint frames the matrix is therefore
$$
 \begin{pmatrix}a_1/a_0 & a_0a_1(I+j_1-j_0)\\0 & a_0/a_1\end{pmatrix}.
 \tag{1}
$$

## Averaging over the starting phase

Write $\langle\cdot\rangle$ for the average over a full period in $s$. Suppose $\|F(s,t)\|\le S$ at every starting phase, where the norm is the Euclidean operator norm and $S\ge1$. A determinant-one matrix has singular values $\lambda,\lambda^{-1}$ with $\lambda\ge1$. Subtracting 2 from its squared Frobenius norm gives $(\lambda-\lambda^{-1})^2$. From (1) this is the squared upper-right entry plus $(a_1/a_0-a_0/a_1)^2$. In particular
$$
 I+j_1-j_0\le \frac{S-S^{-1}}{a_0a_1}.
$$
Period averaging removes the $j$ difference and gives $\langle I\rangle=t\langle r^{-2}\rangle$. Cauchy-Schwarz bounds $\langle(a_0a_1)^{-1}\rangle$ by $\langle a^{-2}\rangle$. Hence a necessary condition for the uniform bound is
$$
 t\ \le\ (S-S^{-1})\rho,\qquad
 \rho=\frac{\langle(r^2+(r')^2)^{-1}\rangle}{\langle r^{-2}\rangle}<1 .
 \tag{2}
$$
Strictness holds because the radius varies on an open time interval. Indeed a constant positive $r$ would force $1-r=(4/3)rA^2h^2$ both at the field zero and at its nonzero turning value. For a constant radius the rotation transfer is the free shear with entries $(1,t;0,1)$, and the bound becomes an equality at $t=S-S^{-1}$.

With $S=100$, (2) fails at $t=99.99$. Thus for some phase the norm is strictly greater than 100. Choose a unit right singular vector in this rotation block and perturb the full centered initial state by $\delta$ in that direction. Smooth dependence of the flow near the compact reference orbit up to this finite time gives a final error divided by $\delta$ tending to $\|F(s,t)\|>100$. Every sufficiently small positive $\delta$ along the chosen direction violates the guarantee. The construction also works at every $t>99.99\rho$. It concerns the uniform fixed-orientation guarantee and leaves open full orbital stability, where a spatial rotation is allowed.

**Source and scope.** Reconstruction of an angle from conserved angular momentum is classical in mechanics. The finite-time singular-value obstruction uses the particular scalar rotation block of this Hamiltonian. [Marsden, *Lectures on Mechanics*, Chapter 6](https://www.cds.caltech.edu/~marsden/volume/LecturesOnMechanics/lom.pdf#page=131) · [Independent review](../reviews/CP-007B.md)
