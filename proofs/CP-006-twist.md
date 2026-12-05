# R-029 · Nonlinear stability of the radial standing wave

**DERIVED · Q-019.** Fix the orientations of the equilateral outer triangle and of the scalar internal polarization in [M-003](../models/M-003.md). In the resulting two-degree-of-freedom Hamiltonian system, every sufficiently small nonzero standing wave of [R-024](CP-005-standing.md) is orbitally Lyapunov stable. Initial perturbations within this subsystem may also change the energy. On each fixed energy, invariant closed curves of the two-dimensional return map surround the wave. The angle change per return has nonzero derivative with respect to the transverse oscillator action. The larger perturbation space of Q-018 includes additional modes.

## An analytic return map despite the vanishing field amplitude

Let $\omega=\sqrt8$, $X=\sqrt3(r-1)$, $P=\sqrt3\dot r$, and $I=(X^2+P^2)/2$. For nonzero field action $J$, use canonical phase $\phi$ with $f=\sqrt{2J/\omega}\cos\phi$ and $\dot f=-\sqrt{2\omega J}\sin\phi$. From the conserved energy in R-017 the shifted Hamiltonian $h=\mathcal H+3/2$ is exactly

$$
h=I+D(X,\phi)J,\qquad
D=\omega+(\kappa X+\mu X^2)(1+\cos2\phi),\qquad
\kappa=\frac4{\sqrt3\,\omega},\quad \mu=\frac2{3\omega}.
$$

Near the equilibrium $D>0$, and $\dot\phi=D$. On a physical energy section $I<h$ the phase increases monotonically. Taking $\phi$ for time, the equations for $X,P$ are Hamiltonian with

$$
K_h(X,P,\phi)=-J=\frac{I-h}{D(X,\phi)}.
$$

In fact implicit differentiation of the energy equation gives $(K_h)_P=h_P/h_J$ and $(K_h)_X=h_X/h_J$, where the right sides are partial derivatives of the original Hamiltonian. On a fixed small disk around $(0,0)$ the quotient defining $K_h$ is analytic in $X,P,h$ for all real $\phi$, including $h=0$. Its time-$2\pi$ map $T_h$ is therefore analytic near the origin in these parameters and is exact symplectic. The extension past $I=h$ permits computation of its derivatives on a common neighborhood. Only $J>0$ is used for physical trajectories.

At $h=0$ the origin is fixed and the linear action-angle rotation advances by $2\pi/\omega$. In particular the linear map minus the identity is invertible. The implicit function theorem gives a unique nearby fixed point depending analytically on $h$. For small $h>0$ it is the R-024 standing wave on $\phi=0$: that branch has $f(0)=A>0$, vanishing velocities, $X=O(A^2)$ and $h=4A^2+O(A^4)$ analytic in $A^2$. Its field makes one turn per period, by closeness in rescaled phase to the harmonic oscillator. This fixed point is in the interior of $I<h$ for every sufficiently small $h>0$.

## Birkhoff coefficient on the energy section

Use $X=\sqrt{2I}\cos\theta$, $P=-\sqrt{2I}\sin\theta$ for the following finite polynomial calculation. At $h=0$, put $d=1/\omega$, $c=-\kappa/\omega^2$ and $U=1+\cos2\phi$. The terms of degrees two through four in $X,P$ are

$$
K_2=dI,\qquad K_3=cIXU,\qquad
K_4=IX^2\left(\frac{\kappa^2}{\omega^3}U^2-\frac{\mu}{\omega^2}U\right).
$$

The mean of $K_4$ over the two angles is $(3\kappa^2/(2\omega^3)-\mu/\omega^2)I^2$. To include the cubic terms, write $K_3=\sum_m V_m(I)\cos(\theta+m\phi)$ with $m=0,2,-2$ and

$$
V_0=c\sqrt2 I^{3/2},\qquad V_2=V_{-2}=V_0/2 .
$$

In extended phase space with conjugate momentum $p_\phi$, the generator $\chi=\sum_m V_m\sin(\theta+m\phi)/(d+m)$ satisfies $\{p_\phi+K_2,\chi\}=-K_3$. Here $\{\theta,I\}=\{\phi,p_\phi\}=1$. Pullback by its time-one Hamiltonian map leaves $K_4+\{K_3,\chi\}/2$ at degree four. Different harmonics have zero mean bracket. Each matching pair contributes $-(V_m^2)'/[4(d+m)]$ to the mean of the half-bracket, by differentiation in $I,\theta$. Every nonconstant quartic harmonic can also be removed by a periodic generator since $d$ is irrational. These finite generators are polynomials in the radial Cartesian coordinates with periodic coefficients, and induce symplectic conjugacies on the return section. The resulting coefficient of $I^2$ is

$$
\begin{aligned}
B&=\frac{3\kappa^2}{2\omega^3}-\frac{\mu}{\omega^2}
-\frac{3c^2}{2}\left(\frac1d+\frac1{4(d+2)}+\frac1{4(d-2)}\right)\\
&=-\frac{\mu}{\omega^2}+\frac{3\kappa^2}{4\omega^3(4\omega^2-1)}
=-\frac{121}{186\omega^3}.
\end{aligned}
$$

Thus the limiting return angle has constant term $2\pi d$ and coefficient $4\pi B$ multiplying the canonical action $I$. This computation keeps $h$ fixed through the elimination of $J$ and uses the varying field speed $D$ as the clock.

An independent coefficient check uses the two original oscillator actions. The cubic harmonics of $h$ now have amplitudes $\kappa\sqrt{2I}J$ and half that value for $m=\pm2$. In the same mean bracket formula replace the derivative by $\partial_I+m\partial_J$ and the denominator $d+m$ by $1+m\omega$. Adding the quartic mean $\mu I J$ gives the fourth-degree normal form

$$
I+\omega J+\frac{10}{31\omega}IJ-\frac{61}{186}J^2 .
$$

The $J^2$ term gives the R-024 relative frequency correction $-61A^2/186$ using $J=\omega A^2/2+o(A^2)$. Solving this polynomial for $-J$ at zero energy through order $I^2$ reproduces $B$.

## Invariant curves and orbital stability

For small $h$, the map at its fixed point has determinant one and trace strictly between $-2$ and $2$, by continuity from $h=0$. The limiting multipliers $\exp(\pm2\pi i/\omega)$ have no resonance of orders one through four. Each of these finitely many strict inequalities persists. The cubic Birkhoff coefficient varies continuously since its construction uses the first three derivatives and divides only by the corresponding nonresonant factors. Its angle derivative in the canonical action is therefore $4\pi B+O(h)$ and is nonzero.

**SRC-018 · SOURCE.** The elliptic fixed-point form of Moser's invariant curve theorem applies to an analytic area-preserving surface map under these nonresonance and twist hypotheses. It gives surrounding invariant curves arbitrarily close to the fixed point. For a given $h>0$ choose their annuli inside the physical disk $I<h$. [Wilczak and Barrio, Theorems 2.3 and 2.5](https://doi.org/10.1137/17M1113254) · [Moser's invariant curve theorem](https://www.mathnet.ru/eng/mat236)

The confinement also holds for nearby energies. Fix one small energy $h_0>0$ and a desired neighborhood of its wave. In Birkhoff coordinates at the fixed point, on an annulus $I'=\delta s$, $1<s<2$, the map has the form

$$
\theta_1=\theta+\gamma+\tau\delta s+O(\delta^{3/2}),
\qquad s_1=s+O(\delta^{3/2}),\qquad \tau\ne0 .
$$

Here $I'$ is the local action around the standing wave. The Cartesian remainder after cubic normalization is of order four, giving the stated analytic bounds on a fixed smaller complex annulus in $(s,\theta)$. Choose $\delta$ sufficiently small that the annulus is inside the desired section and the remainder is strictly below the analytic small-twist theorem's threshold proportional to $|\tau|\delta$. The constant advance $\gamma$ can be absorbed by translating $s$ in the integrable twist. After these choices the coordinate chart and annulus are fixed. For all $h$ sufficiently close to $h_0$, the maps $T_h$ are analytically close there to $T_{h_0}$ and meet the same strict smallness condition relative to the same integrable comparison. Exact symplecticity supplies the intersection property. The small-twist theorem gives a surrounding invariant graph in this annulus for each such $h$. Each graph encloses a common disk about the reference fixed point, and its interior is invariant in both time directions. [Analytic small-twist statement, p. 210](https://doi.org/10.1017/S0143385700005514)

On a sufficiently small surrounding tube $J$ stays positive and $D$ stays bounded away from zero. Continuous dependence over one compact phase interval takes a small trapping disk into any prescribed tube about the periodic orbit, uniformly for nearby energies. An initial condition close to any phase of the orbit reaches this section in bounded time and stays trapped on all later and earlier returns. Thus the entire motion remains close up to phase in the specified subsystem. In the full centered Hamiltonian system the return section has additional transverse dimensions, and these invariant curves give no barrier to motion in those directions.
