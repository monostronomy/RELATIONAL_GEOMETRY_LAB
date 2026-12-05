# R-025 · Linear stability of the small standing waves

**DERIVED · Q-017.** For each sufficiently small nonzero amplitude $A$, all 24 Floquet multipliers of the centered M-003 standing wave have modulus one. Eighteen lie away from $1$ and are semisimple. The multiplier $1$ has three Jordan blocks of size two. They give linear drift in time phase, spatial orientation and internal polarization when energy or the corresponding angular momentum is varied. Every linear variation preserving all three integrals to first order is bounded for all time. In the real, fixed-polarization equilateral subsystem, the return map on a fixed-energy section has one nonreal conjugate pair of unit multipliers. Nonlinear orbital stability of the standing wave remains open. [Hamiltonian and integrals](../models/M-003.md) · [Standing-wave construction](CP-005-standing.md)

## Multipliers away from one

Write $Z_A(s)$ for the full standing-wave state, $P(A)=2\pi/\Omega(A)$ for its field period and $M_A$ for the derivative of the time-$P(A)$ flow with respect to the initial state at $Z_A(0)$. The eigenvalues of this matrix are the Floquet multipliers. The centered configuration space has six spatial and six internal coordinates. Use orthonormal coordinates there and the corresponding momenta. The orbit lies in the smooth triangle chamber, and R-024 provides analytic dependence on $A$ on a common compact time interval about one period. Thus $M_A\to M_0$, the linearized flow at the equilibrium over time $P(0)=2\pi/\sqrt8$.

At $A=0$, the field vanishes and the mixed spatial and internal Hessian blocks vanish. The linearization consists of independent unit-mass oscillators. The spatial Hessian of $V$ gives frequencies $0$ (one spatial rotation), $1/\sqrt2$ (two shears), and $1$ (three modes). For each of the two internal components, the scalar graph Laplacian at radius one gives $\sqrt8$ (one mode) and $\sqrt{14}$ (two modes). The zero-frequency mode has equations $\dot q=p,\ \dot p=0$. [Spatial Hessian, R-006](CP-002.md#r-006--local-attraction-and-its-scope) · [Internal eigenvalues, R-019](../models/M-003.md#r-019--orbital-stability-at-small-nonzero-amplitude)

A nonzero frequency $\nu$ contributes $\exp(\pm 2\pi i\nu/\sqrt8)$. Outside $1$, the positive-frequency phases, reduced modulo one turn, are $1/4$, $1/\sqrt8\in(0.35,0.36)$ and $\sqrt7/2-1\in(0.32,0.33)$. These are distinct and strictly between zero and a half turn. At any one of the six nonreal multipliers, all eigenvectors of $M_0$ therefore come from oscillators with a common frequency and a common sign of the phase. Their total algebraic multiplicity is eighteen. The remaining six multipliers equal $1$, two from spatial rotation and four from the two internal $\sqrt8$ oscillators.

Here is the unit-circle argument, including repeated frequencies. Write $\mathbb J=\left(\begin{smallmatrix}0&\mathrm{Id}\\-\mathrm{Id}&0\end{smallmatrix}\right)$. For a symmetric Hamiltonian Hessian $K(s)$ the fundamental matrix $Y'=\mathbb J K(s)Y$ preserves $Y^\top\mathbb JY=\mathbb J$ when $Y(0)=\mathrm{Id}$, by differentiating. In particular every $M_A$ preserves the Hermitian form $[z,w]=-i\bar z^\top\mathbb J w$. At a nonreal multiplier of $M_0$, an eigenvector is $(q,\pm i\nu q)$ with the common sign above, so $[z,z]=\pm2\nu\|q\|^2$ on its entire eigenspace.

An eigenvector of any $M_A$ for $|\lambda|\ne1$ has $[z,z]=0$ by invariance of the form. At a nonsemisimple unit multiplier, a Jordan chain $M_A z=\lambda z$, $M_A w=\lambda w+z$ also gives $[z,z]=0$ from $[M_A z,M_A w]=[z,w]$. If either defect could occur arbitrarily close to $A=0$ in a nonreal cluster, a subsequence of normalized such eigenvectors would limit to a unit eigenvector of $M_0$ in that cluster with $[z,z]=0$. This contradicts definiteness. By continuity of the characteristic roots with multiplicity, the eighteen nearby multipliers are unit and semisimple for all sufficiently small $|A|$. This is the definite-sign argument for periodic linear Hamiltonian systems. **SRC-016 · SOURCE.** [Gel'fand and Lidskii, *On the structure of the regions of stability of linear canonical systems of differential equations with periodic coefficients* (1955)](https://www.mathnet.ru/eng/rm7943)

## The three neutral blocks

Each construction below takes place in the full variational equations along $Z_A$. The three pairs of solutions are independent. The first changes the radial and parallel-field data, the second displaces the spatial sites tangentially to the triangle, and the third displaces only the field perpendicular to its polarization. This supplies six dimensions at $1$, exhausting the cluster by the preceding count.

**Time phase and energy.** The time tangent $v=\dot Z_A(0)$ is a nonzero periodic variation when $A\ne0$. Differentiating the periodicity identity in the amplitude parameter gives

$$
M_A v=v,\qquad (M_A-\mathrm{Id})\partial_A Z_A(0)=-P'(A)v .
$$

R-024 and analyticity give $P'(A)=P(0)[(61/93)A+O(A^3)]$, which is nonzero for small $A\ne0$. At the initial turning point the restricted energy satisfies $\mathcal H(Z_A(0))=-3/2+4A^2+O(A^4)$ by R-017. Its derivative is $8A+O(A^3)$. Thus changing amplitude gives a generalized eigenvector transverse to the energy level.

**Spatial orientation and spatial angular momentum.** Allow the three spatial sites to take the form $r(s)R_{\vartheta(s)}n_i$, where $R_\vartheta$ is rotation through $\vartheta$, keeping the centered fourth site and the field $e_i f\xi$ of R-024. All spatial forces stay radial. The tangential equation gives the constant spatial angular momentum $j_x=3r^2\dot\vartheta$. The radial acceleration acquires the centrifugal term $r\dot\vartheta^2$, and the field equation depends only on $r$. Linearizing at $j_x=0$ therefore leaves $r,f$ unchanged for an angular displacement or a first-order spin with their initial data fixed. The full-period map for these variations is

$$
(\delta\vartheta,\delta j_x)\longmapsto
\left(\delta\vartheta+\delta j_x\int_0^{P(A)}\frac{ds}{3r(s)^2},\ \delta j_x\right).
$$

The integral is positive. The periodic radial variables at both ends give the same identification of these two coordinates with spatial displacements and momenta.

**Polarization and internal angular momentum.** Let $J$ now denote a quarter turn in the internal plane and vary the internal field by $\delta u_i=e_i w J\xi$ with $\delta x=0$. The variation of every squared field difference is zero to first order. The internal Laplacian has eigenvector $e$ all along the standing wave, so $\ddot w+4(1+r^2)w=0$. In phase $\tau=\Omega(A)s$, put $\epsilon=A^2$. R-024 gives

$$
w''+\left[1+\epsilon Q(\tau)+O(\epsilon^2)\right]w=0,\qquad
Q(\tau)=\frac{-1+2\cos2\tau}{93}.
$$

One exact solution $h=f/A$ has initial and final phase data $(1,0)$ over $2\pi$. For the solution with initial phase data $(0,1)$ the Wronskian with $h$ is one, so its final data are $(C(A),1)$. To compute $C(A)$, write this second solution as $\sin\tau+\epsilon k(\tau)+O(\epsilon^2)$ using analytic dependence. Then $k(0)=k'(0)=0$ and

$$
k''+k=-Q\sin\tau=\frac{2\sin\tau-\sin3\tau}{93},\qquad
k(2\pi)=\int_0^{2\pi}\sin(2\pi-s)\frac{2\sin s-\sin3s}{93}\,ds=-\frac{2\pi}{93}.
$$

Thus $C(A)=-2\pi A^2/93+O(A^4)$ is nonzero. The first solution is an infinitesimal polarization rotation up to a constant multiple. The second changes internal angular momentum by $A\Omega(A)$ at the turning point, since $\|e\|=1$ and $\dot f(0)=0$. This yields the third size-two Jordan block.

## Bounded transverse variations and the scalar return map

The three conserved quantities are $\mathcal H$, $j_x$ and the internal angular momentum $j_u$. Each differential at $Z_A(0)$ is invariant under $M_A$ and vanishes on the eighteen eigendirections with multipliers different from $1$. On the three generalized eigenvectors just constructed the matrix of these differentials is diagonal in order, with diagonal entries $8A+O(A^3)$, $1$ and $A\Omega(A)$. Indeed the amplitude family has both spins zero, while the two spin variations start with only a change of velocity from a state at rest. All three differentials vanish on the three periodic generators of phase and rotations. Consequently a variation tangent to all three conserved levels is a sum of bounded nonreal Floquet modes and periodic generators. The fundamental matrix is bounded over one period, so boundedness of its iterates gives boundedness for all positive and negative times. For general variations each Jordan block can add growth linear in the number of periods along its periodic generator.

Within the real, fixed-polarization equilateral subsystem there are four phase-space dimensions, with coordinates $(r,f,\dot r,\dot f)$. At $A=0$ this subsystem contributes the radial pair $\exp(\pm 2\pi i/\sqrt8)$ and two unit multipliers from $f$. For small $A\ne0$ the two neutral directions are precisely the first block above. Fixing the energy removes its generalized direction. Take the local section $\dot f=0$ through the initial turning point. Since $\ddot f(0)=-4(1+r(0)^2)A\ne0$, the section is transverse to the flow. Its return near time $P(A)$ has derivative given by the full-period variation projected back to the section along the time tangent, by differentiating the return time. On the fixed-energy level this identifies the section derivative with the induced operator on the energy tangent space modulo that time tangent. The remaining two-dimensional map has the nonreal unit pair approaching $\exp(\pm 2\pi i/\sqrt8)$ and all its linear iterates are bounded. The calculation concerns infinitesimal perturbations of the small standing family at its tuned radius. Finite-perturbation stability and the behavior at larger amplitudes require further analysis.

## R-026 · The shear modes stay in exact resonance

**DERIVED · Partial result for Q-018.** The two shear multipliers near $+i$ remain equal at each sufficiently small nonzero $A$. This $1:1$ relation persists after fixing the three integrals to first order and removing the phase and rotation directions.

**Proof.** Each symmetry of the equilateral triangle acts by its spatial orthogonal map and the corresponding permutation of the outer labels. On the internal plane it permutes the labels while leaving the internal vectors themselves unchanged. These transformations preserve the Hamiltonian and fix the entire standing trajectory point by point. The derivative of its period map therefore commutes with this six-element group. At $A=0$ the two-dimensional complex eigenspace at $+i$ is parametrized by complexified traceless symmetric spatial shear matrices $T$; the momentum is $iT/\sqrt2$ in the same coordinates. A triangle rotation by $2\pi/3$ conjugates $T$ and rotates its two shear coefficients by $4\pi/3$. Its two complex eigenlines are distinct, and a triangle reflection interchanges them. This makes the group representation irreducible.

Take a small circle enclosing only $+i$ in the spectrum at zero amplitude. For the nearby matrices the spectral projection, obtained by integrating $(z\,\mathrm{Id}-M_A)^{-1}/(2\pi i)$ around that circle, commutes with every triangle symmetry. Its restriction to the original eigenspace is an isomorphism onto the new two-dimensional cluster because it tends to the identity there. The action on this two-dimensional shear cluster is therefore still irreducible. A commuting period map preserves the two lines of the triangle rotation, and its two scalars agree because they commute with the reflection that exchanges the lines. This proves the exact equality. R-025 shows these modes are tangent to all three conserved levels. Their multipliers differ from one, so quotienting by the three neutral symmetry directions preserves the two shear modes. At zero amplitude the quarter-turn multiplier also obeys $i^4=1$, a $1:4$ resonance of the limiting return map. For small nonzero amplitude the $1:1$ relation is exact, while the change of the common phase from a quarter turn still needs to be calculated.

**FAIL-005 · FAILURE of the energy-minimum argument.** The integrals in R-016 do not isolate the standing orbit on a return section. At its initial turning point all velocities vanish. Fix its nonzero amplitude $A$ and energy $H_A$. Shear the equilateral positions slightly to a nonequilateral centered configuration $X$ with its fourth label at the center. Keep all velocities zero and put $u_i=e_i f\xi$, where $\xi$ is the original unit polarization. Set

$$
C(X)=\tfrac12\sum_{i<j}(1+d_{ij}^2)(e_i-e_j)^2,\qquad
f=\operatorname{sgn}(A)\sqrt{\frac{H_A-V(X)}{C(X)}} .
$$

For sufficiently small shear the radicand is positive by continuity from $f^2=A^2$, and the resulting states have precisely the same energy and two zero angular momenta. They lie on the section $\langle\dot u,e\xi\rangle=0$, transverse since $\ddot f(0)\ne0$ at the standing orbit. The sheared geometry is absent from every time translate and spatial rotation of that orbit. At fixed geometry one may also vary $f$ while keeping both spins zero. The derivative of the energy there is $2C(X)f\ne0$, excluding a constrained energy extremum at the turning point. These facts obstruct an argument like R-021. They give no trajectory departing the orbit's neighborhood. Nonlinear orbital stability remains unresolved.
