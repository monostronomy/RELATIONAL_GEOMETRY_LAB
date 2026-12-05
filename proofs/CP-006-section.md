# R-031 · The shear quartic on the standing-wave energy section

**DERIVED · Q-021.** Consider the small nonzero standing wave of [R-024](CP-005-standing.md). Keep one fixed internal polarization, reduce spatial rotation at zero spatial angular momentum, and take a return section on the wave's energy. In the canonical shear coordinates described below the pure shear part of the resonant quartic generating Hamiltonian, per radian of field phase, is

$$
C_J(A)J^2+C_L(A)L^2,\qquad
C_J(A)=-\frac{17303}{169632\,\Omega}+O(A^2),\qquad
C_L(A)=\frac{13}{48\,\Omega}+O(A^2),\qquad \Omega=\sqrt8 .
$$

Here $A=f(0)$ is the R-024 amplitude and $\Omega$ is the zero-amplitude field frequency. $J$ is total shear action and $L$ is the difference of the two circular shear actions of [R-028](CP-006-shear.md). Both have degree two in the shear coordinates. The other free transverse variables are set to zero when extracting this polynomial from the normalized return map. Their nonlinear evolution and the higher-order terms still enter the question of stability.

## The joint equilibrium normal form

Work near the radius-one triangle, where spatial rotation acts freely. Taking its angle as a local cyclic coordinate and setting its conjugate momentum to zero gives an analytic reduced Hamiltonian. For example the three outer positions relative to their own centroid have the local coordinates of R-028. Add the moving outer centroid in this same rotating spatial frame, put the fourth position at minus three times the outer centroid, and take the internal field in scalar label coordinates. The change to positions and their conjugate momenta is regular here. Fixing the internal polarization includes the scalar fields at all four labels, with their mean removed.

Use a clock oscillator of frequency $\Omega$ and action $K$ for the collective field label $e$ of M-003. Write $z$ for all other real oscillator coordinates and momenta. Let $H_T(z)$ be their quadratic Hamiltonian. Their frequency groups are two shears at $\nu=1/\sqrt2$, three spatial oscillators at $1$, and two remaining internal oscillators at $\sqrt{14}$, by [R-025](CP-005-floquet.md). Thus $\Omega=4\nu$. The numbers $1,\nu,\sqrt{14}$ are rationally independent: in the field $\mathbb Q(\sqrt2,\sqrt7)$ the conjugation changing the sign of $\sqrt7$ removes the last coefficient in a rational relation, and $\sqrt2$ is irrational.

Apply finite polynomial canonical normalization through degree five to the shifted energy $h=\mathcal H+3/2$. At each degree keep the monomials with zero frequency for the quadratic flow, dividing each remaining coefficient by its nonzero homological divisor. Choose zero resonant part in each generator. This commutes with triangle symmetries and simultaneous reversal of all internal displacements and momenta. The latter acts as a half-turn of the clock and a minus sign on the remaining internal oscillators. [Finite normalization and conventions](CP-006-shear.md#removal-of-cubic-terms)

In a resonant complex monomial let $m_c,m_s,m_1,m_w$ count the positive minus negative oscillator factors in each group, starting with the clock. Independence gives $m_1=m_w=0$ and $4m_c+m_s=0$. Through degree four all four counts vanish, so there is no cubic and any quartic depends on the clock only through $K$. At degree five the only possible imbalance uses one clock factor and four shears. Such a monomial changes sign under internal reversal and its coefficient is zero. Fully balanced counts have even total degree. The result in Cartesian variables is

$$
h=\Omega K+H_T(z)+Z_4(z,K)+R_6,\qquad R_6=O(\|(z,\text{clock})\|^6).
\tag{1}
$$

Restricting $Z_4$ to the shear and clock variables gives $aJ^2+bL^2+\beta KJ+\gamma K^2$. The triangle group acts irreducibly on the two shear coordinates, so its invariant balanced shear quadratic is a multiple of $J$. R-028 gives $a=-5/48$, $b=13/48$, while [R-029](CP-006-twist.md) gives $\gamma=-61/186$. These restrictions agree with normalization in the full space. The zero-field, zero-outer-centroid spatial subsystem of R-028 and the equilateral collective-field subsystem of R-029 are symplectic coordinate subspaces and invariant for $h$. Tangency means the Hamiltonian has no terms linear in the complementary coordinates with all other factors in the subspace. The quadratic flow preserves each splitting, so homological inversion preserves tangency. Poisson brackets preserve it as well, by restriction of the Hamiltonian vector fields. Thus normalizing then restricting gives the same retained quartic in each calculation.

## Uniform control of the section jets

It suffices to take $A>0$, as reversing $A$ shifts the field phase by half a cycle. In the normalized coordinates write the clock as $(\sqrt{2K}\cos\phi,-\sqrt{2K}\sin\phi)$ in oscillator-normalized canonical coordinates. The standing energy is $h_A=\Omega^2 A^2/2+O(A^4)$. Put $z=Ay$, $K=A^2 k$ and $e_A=h_A/A^2$. On one fixed small complex ball in $y$ and a strip about real $\phi$, the solution of (1) has $k$ close to $\Omega/2$: the leading solution is $(e_A-H_T(y))/\Omega$. Taking the square root on that positive branch gives an analytic equation with derivative $\Omega+O(A^2)$ in $k$. In these scaled variables $R_6/A^2=O(A^4)$ uniformly on that domain because all original normalized Cartesian arguments are $O(A)$. Implicit inversion and Taylor expansion give

$$
-K=\frac{H_T(z)-h_A}{\Omega}
+\frac1\Omega Z_4\!\left(z,\frac{h_A-H_T(z)}{\Omega}\right)+A^6 E_A(y,\phi),
\tag{2}
$$

where $E_A$ is uniformly bounded and analytic on a smaller fixed domain. In particular the fourth physical derivatives of the error in $z$ are $O(A^2)$ by Cauchy's estimates. This scaling permits the physical domain of the field phase to shrink with $A$.

Use $\phi$ as time, since the derivative of the energy with respect to $K$ is positive. As in R-029 the reduced Hamiltonian is $-K$. In variables $y$ its generator is $-K/A^2$. Let $T_A$ be the half-turn flow from $0$ to $\pi$ followed by the internal reversal returning the clock to the starting section. This reversal negates the two nonclock internal modes and their momenta and fixes every spatial mode. The full return is $T_A^2$ by symmetry. A phase section chosen after the canonical transformation gives a symplectically conjugate return to the original turning-point section, by flowing between the sections on the fixed energy. The physical standing orbit is fixed by the compensated half return since it has the same symmetry and one clock winding per full period.

For comparison let $T_A^0$ be the analogous compensated half-flow of the displayed polynomial in (2), omitting its remainder. Its Hamiltonian has only constant, quadratic and quartic terms in $z$, so it fixes zero and its map has zero quadratic jet there. The scaled vector fields differ by $O(A^4)$ with all derivatives on a smaller ball. Their time-$\pi$ maps differ by $O(A^4)$ there, by the finite-time ODE estimate and restriction to initial data whose flows stay inside the common domain. Cauchy estimates and returning to $z$ bound the differences of the physical map jets of orders $j=0,1,2,3$ by $O(A^{5-j})$.

The limiting linear compensated map has no eigenvalue one. Its eigenangles are $\pm\pi\nu/\Omega$, $\pm\pi/\Omega$, and $\pi\pm\pi\sqrt{14}/\Omega$. The R-024 orbit intersects this section at $y=o(1)$: before normalization only its clock has order $A$, and the normalization is tangent to the identity. Local uniform invertibility of the fixed-point equation gives $y_*=O(A^4)$ from the map error at zero. Centering the true map there preserves the scaled $O(A^4)$ jet estimates, since the comparison maps and their derivatives are uniformly bounded on the scaled ball. Thus these comparisons also hold at the actual fixed point.

## Extracting the balanced quartic

The positive shear eigenspace of the half map is isolated from every other cluster. Its triangle-group action is the standard irreducible two-dimensional complex representation and its two shear eigenvalues coincide, as in [R-026](CP-005-floquet.md#r-026--the-shear-modes-stay-in-exact-resonance). The half map commutes with the same group. It acts as a scalar on this cluster, whose real form is symplectic together with its conjugate. Use a symplectic shear frame intertwining the group action and tending to the R-028 frame. It can be obtained by spectral projection of that frame followed by normalization of the definite Hermitian symplectic form. This changes the shear subspace by $O(A^4)$ relative to $T_A^0$, whose quadratic Hamiltonian preserves it by frequency balance. An equivariant choice of the common complex phase does not affect $J$ or $L^2$.

To fix the quartic convention, first remove the quadratic terms of the centered return map by a cubic Hamiltonian change of coordinates. All its divisors stay bounded away from zero. Indeed a limiting resonant cubic for the compensated half map would require $m_1=m_w=0$ by the same rational independence. The count of nonclock internal factors would then be even, so its reversal sign is positive. This leaves $m_s$ divisible by eight, forcing $m_s=0$ in degree three, which would give even degree. The inverse of this finite-dimensional homological operator remains bounded by continuity. Since the true quadratic map jet is $O(A^3)$, this change has coefficients $O(A^3)$ and preserves the $O(A^2)$ comparison of cubic map jets.

Factor out the linear map. The remaining cubic vector term is the Hamiltonian vector field of a homogeneous quartic: the map is symplectic and has no quadratic term, so contraction of the cubic vector with the symplectic form is closed and has a polynomial primitive. Restrict that quartic to the shear eigenspace and retain its common-phase average. This removes exactly the unbalanced pure shear harmonics of the compensated half map at small $A$. At $A=0$ the half shear phase is $\pi/4$, so the degree-four imbalances $\pm2,\pm4$ have phase factors bounded away from one. A quartic involving other variables cannot contribute to this projection because the linear map preserves the shear subspace. This procedure needs no division by a small splitting between spectator modes. In circular shear variables the two triangle-rotation weights are opposite and the reflection interchanges them. With two positive and two negative factors, a triangle-invariant balanced monomial must use equal numbers of each circular polarization and its conjugate: a nonzero difference of at most two cannot be divisible by three. Reflection leaves just $J^2$ and $L^2$ as a basis of invariant quartics.

Divide the projected generator by $\pi$ to express it per radian of field phase. For the full return divided by $2\pi$ the same balanced coefficient results, since the two half-return contributions on this space agree. The preceding jet estimates compare it to $T_A^0$ with error $O(A^2)$. For the comparison map the pure shear quartic in (2) commutes with its scalar shear rotation, so its integrated generator is exactly $\pi$ times that quartic at this order.

It remains to determine $\beta$. In (2) the linearized shear phase in turns per full field period is

$$
\frac{\nu}{\Omega}+\frac{h_A}{\Omega^2}
      \left(\beta-2\gamma\frac{\nu}{\Omega}\right)+O(A^4).
$$

Here the $O(A^4)$ bound for the linear map jet justifies comparison with the actual phase. [R-027](CP-006-detuning.md) gives its $A^2$ coefficient $c=1555/42408$. Hence $\beta=2c+2\gamma\nu/\Omega=-31/342$.

One can check $\beta$ independently before taking the section. In the unit-mass coordinates of R-027 and R-028 the direct term $(2/3)f^2|q|^2$ contributes $2/(3\Omega\nu)=1/3$ to $KJ$. The cubics $g B|q|^2$ and $g_f B f^2$ force the same breathing oscillator, with $g=1/(4\sqrt3)$ from R-028 and $g_f=4/\sqrt3$ from R-029. Eliminating a unit-mass oscillator of frequency $m$ forced by a cubic term $wU$ contributes $-\langle U(m^2+\mathcal D^2)^{-1}U\rangle/2$ at zero free amplitude of that oscillator, where $\mathcal D$ differentiates along the remaining quadratic flow. This follows from the generating function in equation (4) of R-028 with the momentum coefficient $-(m^2+\mathcal D^2)^{-1}U$. For the breathing cross term only the means of $|q|^2$ and $f^2$ match in frequency, giving $-g g_f/(\Omega\nu)=-1/6$. The mixed stiffness of R-027 gives cubic coupling $g_w f q\cdot w$ to the two outer field modes with $g_w=2\sqrt{2/3}$ and $m^2=14$. Each product $f q_i$ splits into two harmonics of equal mean square at $\Omega\pm\nu$, so their combined contribution to $KJ$ is

$$
-\frac{g_w^2}{4\Omega\nu}
\left(\frac1{14-(\Omega+\nu)^2}+\frac1{14-(\Omega-\nu)^2}\right)=-\frac{44}{171}.
$$

These terms exhaust the mixed coefficient. The direct field Hessian on the shears and the field-dependent spatial-to-internal mixed Hessian are exactly the blocks computed in R-027. A cubic independent of the field can pair with the $f^2$ forcing only through the breather, since the field's collective mode exerts a radial force at the reference triangle. The three contributions sum to $-31/342$. Substitution of $H_T=\nu J$ on the pure shear space in (2) now gives

$$
C_J(A)=\frac{a-\beta\nu/\Omega+\gamma(\nu/\Omega)^2}{\Omega}+O(A^2),
\qquad C_L(A)=\frac b\Omega+O(A^2).
$$

The coefficients in the statement follow from $\nu/\Omega=1/4$. The energy constraint changes the $J^2$ term. The positive $L^2$ coefficient persists for sufficiently small nonzero waves and distinguishes the two shear polarizations already in the normalized cubic return dynamics.
