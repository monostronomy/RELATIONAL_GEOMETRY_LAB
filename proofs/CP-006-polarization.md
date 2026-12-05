# R-032 · Stability under changes of polarization and spin in the equilateral family

**DERIVED · Q-022, partial result for Q-018.** Fix a sufficiently small standing-wave amplitude $A>0$ of R-024. Allow an arbitrary orientation of the equilateral triangle and a two-component internal field in the collective label mode $e=(1,1,1,-3)/\sqrt{12}$. Within this invariant family the wave is orbitally Lyapunov stable under all sufficiently small perturbations, including perturbations of the energy and of both angular momenta.

More precisely, let $Z_A(t)$ be the standing-wave state, including velocities. Let $\mathcal O_A$ be the union of all $Z_A(t)$ and their independent rotations in the spatial and internal planes. Distance to $\mathcal O_A$ uses the Euclidean norm on centered positions, fields and their velocities. For every $\varepsilon>0$ there is a $\delta>0$ such that every initial state in the specified family within $\delta$ of $\mathcal O_A$ exists for all time and stays within $\varepsilon$ of $\mathcal O_A$. The size of $\delta$ may depend on $A$. The admissible perturbations preserve the equilateral shape and the label mode $e$. [Standing family, R-024](CP-005-standing.md) · [Fixed-polarization stability, R-029](CP-006-twist.md)

## Invariant family and turning section

Use the three reference directions $n_i$ of M-003, rotation $R_\theta$ in the spatial plane and a vector $U$ in the internal plane. The positions and field are

$$
 x_i=rR_\theta n_i\quad(i\leq3),\qquad x_4=0,\qquad u_i=e_i U\quad (i\leq4),\qquad r>0 .
$$

Their velocities are the derivatives of this parametrization. The internal Laplacian acts by $4(1+r^2)$ on $e$. Every outer spatial force is radial with scalar component $1-r-(4/3)r|U|^2$, and their sum and the fourth force vanish. The tangential equation gives constant spatial momentum $\ell=3r^2\dot\theta$. With $\Pi=\dot U$, the other equations and the internal spin are

$$
 \ddot r=1-r-\tfrac43r|U|^2+\frac{\ell^2}{9r^3},\qquad
 \dot\Pi=-4(1+r^2)U,\qquad j=U\times\Pi .
$$

These equations prove invariance and conservation of $j$. They are analytic in Cartesian $U,\Pi$ even at $U=0$. Write $X=\sqrt3(r-1)$, $P=\sqrt3\dot r$ and $I=(X^2+P^2)/2$. The shifted energy and canonical one-form restricted to this family are

$$
 h=\mathcal H+\tfrac32=I+\frac{\ell^2}{6r^2}
       +\tfrac12|\Pi|^2+2(1+r^2)|U|^2,\qquad
 \alpha=P\,dX+\ell\,d\theta+\Pi\cdot dU . \tag{1}
$$

This follows by summing the kinetic energies of the three rotated radii and using $\sum e_i^2=1$. The radial width force and the scalar graph eigenvalue are calculated in [M-003, R-016](../models/M-003.md#r-016--reciprocal-equations-and-a-periodic-solution).

Choose a turning point of the standing wave with $|U|=A$ and let $h_A$ be its energy (1). For a nearby section use $F=U\cdot\Pi=0$ at an outer maximum of $|U|$. Set $\theta=0$ and rotate $U$ onto the positive first internal axis in the representative of each rotation orbit. In this representative

$$
 U=(s,0),\qquad \Pi=(0,j/s),\qquad
 I+\frac{\ell^2}{6r^2}+\frac{j^2}{2s^2}+2(1+r^2)s^2=h .
 \tag{2}
$$

Let $r_*(t)$ denote the standing-wave radius. The reference has $(h,\ell,j)=(h_A,0,0)$, $s=A$, and radial coordinates $(X_A,0)$ with $X_A=\sqrt3(r_*(0)-1)$. At this point the derivative of the left side of (2) in $s$ is $4(1+r_*(0)^2)A>0$. Thus $s>0$ is analytic in $(X,P,h,\ell,j)$ on a common neighborhood of this point at fixed $A$. On each fixed triple of integrals the induced two-form on the section is $dX\wedge dP$. Indeed the gauge representative pulls back $\alpha$ to $P\,dX$ since $\Pi$ is perpendicular to $dU$ there. This representation uses the direction of $U$ only at the turning section.

## Return map with three varying integrals

Start from (2) and solve the equations in Cartesian field variables. At a turning point

$$
 \dot F=|\Pi|^2-4(1+r^2)|U|^2 .
$$

At the reference return at the full field period $P(A)$ this equals $-4(1+r_*(0)^2)A^2<0$. The implicit function theorem therefore gives a return time near $P(A)$ analytic in the section coordinates and the three integrals. This picks the second outer maximum after the initial one, across the opposite turning point near $P(A)/2$. Indeed the reference has two maxima and two minima per period since its scalar oscillator phase increases strictly. Its minima have $U=0$, $\Pi\ne0$ and hence $\dot F>0$. All four crossings are simple and persist under sufficiently small perturbations. The Cartesian solution passes regularly through $U=0$ at zero spin. The final state again has $|U|>0$, so (2) represents it after rotations. Write $T_{h,\ell,j}$ for the resulting map on $(X,P)$. The section derivative and finite-time analytic dependence give analytic dependence of the map on all five variables on a possibly smaller common neighborhood.

On each fixed triple $T_{h,\ell,j}$ preserves $dX\wedge dP$. To see this, evaluate the ambient symplectic form on two variations at that triple. Differentiating a variable-time flow adds multiples of the Hamiltonian vector field at the return, whose pairing with either variation is zero because $dh=0$. Aligning the final angles adds infinitesimal rotation generators, whose pairings also vanish because $d\ell=dj=0$. The flow and both rotations preserve the ambient form. This proves the claim, and on a local section disk the map is exact symplectic since every closed one-form is exact there.

At $\ell=j=0$, fixing the initial internal direction makes the Cartesian field a scalar oscillator on that line. The successive signed outer maxima at times near $P(A)/2$ and $P(A)$ are negative and positive, respectively. Thus the map just defined agrees locally, for zero spins, with the full-period map in R-029. Its fixed point at $h_A$ is elliptic, has no multiplier resonances of orders one through four, and its first twist coefficient is nonzero for every sufficiently small fixed $A>0$. The derivative minus the identity is invertible. The analytic fixed-point continuation, these finite nonresonance conditions and the nonzero twist all persist for nearby $(h,\ell,j)$. [Twist computation and hypotheses, R-029](CP-006-twist.md#birkhoff-coefficient-on-the-energy-section)

## Uniform confinement near one wave

Fix $A>0$ in that range and choose a sufficiently small disk on the section around $(X_A,0)$. Use Birkhoff coordinates of the reference map $T_{h_A,0,0}$. On an annulus with radial action $I'=\eta v$, $1<v<2$, the angular advance is $\gamma+\tau\eta v+O(\eta^{3/2})$ and the change in $v$ is $O(\eta^{3/2})$, where $\tau\ne0$. Choose $\eta>0$ so the annulus and its interior lie in the desired disk and the analytic error is strictly below the small-twist bound proportional to $|\tau|\eta$. Keep this annulus and its comparison map fixed. Analytic dependence gives the same strict bound there for every $(h,\ell,j)$ sufficiently near $(h_A,0,0)$. Each map has the intersection property by exact symplecticity. The analytic invariant-curve theorem used in R-029 gives a surrounding invariant graph in this annulus for every such triple. Each graph encloses a common smaller disk around the reference point, and its interior stays inside the chosen disk under forward and inverse returns. [Uniform annulus argument and SRC-018](CP-006-twist.md#invariant-curves-and-orbital-stability)

For the ambient distance, take the representatives (2) of each trapped disk and allow both rotation angles to vary. The representatives are continuous in the integrals and section coordinates. The reference rotations and all phases of one full period form a compact set. Continuous dependence over this finite time, with the return times uniformly near $P(A)$, keeps the trajectory segments between successive trapped returns in any prescribed neighborhood of $\mathcal O_A$ after sufficiently shrinking the disk and integral ranges. Group invariance gives the same conclusion for all rotated representatives.

Every state in the family sufficiently near any phase of $\mathcal O_A$ reaches the common inner disk modulo rotations in bounded time. Indeed the reference trajectory from that phase reaches the chosen outer maximum transversely within at most one full period, and reaches it again one period later. Use a future crossing bounded away from initial time, continuous dependence, and the nonzero $\dot F$ at the crossing. Compactness of the orbit and the rotation groups makes this neighborhood uniform over all starting phases. The same finite-time argument controls the segment before its first trapped return. All subsequent and previous segments stay in the tube just proved. The tube can be chosen with $r$ bounded away from zero and all positions and velocities bounded, giving existence for every positive and negative time. This proves R-032. General changes in the three edge lengths or in the internal label mode lie outside this invariant family.
