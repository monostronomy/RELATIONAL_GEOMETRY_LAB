# R-028 · The equilibrium shear interaction in M-003

**DERIVED · Partial result for Q-018.** At the radius-one triangle with zero field, the two spatial shears have frequency $\omega=1/\sqrt2$. Reduce spatial rotation at zero angular momentum. In mass-normalized canonical coordinates $(q,p)\in\mathbb R^2\times\mathbb R^2$ for the shear, write

$$
 J=\frac{|p|^2+\omega^2|q|^2}{2\omega},\qquad
 L=q_1p_2-q_2p_1,\qquad I_\pm=\tfrac12(J\pm L).
$$

$L$ describes motion in the two shear coordinates. The physical spatial angular momentum has already been fixed to zero. In coordinates tangent to these at the equilibrium, the fourth-order Birkhoff normal form with zero free breathing action has pure shear part

$$
 -\tfrac32+\omega J-\tfrac5{48}J^2+\tfrac{13}{48}L^2
 =-\tfrac32+\omega(I_++I_-)+\tfrac16(I_+^2+I_-^2)-\tfrac34 I_+I_- . \tag{1}
$$

Here the internal field and its velocity vanish, the outer centroid is fixed at the fourth site, and all positions stay in a neighborhood in the smooth triangle chamber. In (1) the two circularly polarized shear oscillations shift one another's frequencies. The quartic truncation preserves their actions individually. The distinction between this equilibrium expansion and the finite-amplitude return map is given below. [Hamiltonian and unit masses, DEF-008](../models/M-003.md#def-008--degrees-of-freedom-and-energy) · [Linear shear resonance, R-026](CP-005-floquet.md#r-026--the-shear-modes-stay-in-exact-resonance)

## Spatial reduction and Taylor expansion

Zero field and zero field velocity are invariant by R-016. In this subspace the width is half the perimeter of the three outer sites. Its gradient at the fourth site vanishes, and its outer gradients sum to zero. The inertia term gives acceleration $-x_i$ at each centered site. Thus $x_4=\dot x_4=0$ persists, as does the zero sum of the three outer positions. These conditions allow every centered outer triangle near the reference triangle.

Identify the spatial plane with $\mathbb C$. Set $\zeta=e^{2\pi i/3}$ and take the reference outer sites $n_j=\zeta^{j-1}$ for $j=1,2,3$. Any nearby centered triangle is the image of these sites by a unique real linear map. It can therefore be written locally as

$$
 x_j=e^{i\phi}(r n_j-v\bar n_j),\qquad r>0,\quad v\in\mathbb C .
$$

The reference triangle has $r=1,v=0$. A spatial rotation changes only $\phi$. Orthogonality of the two label vectors $(n_j)$ and $(\bar n_j)$ in the complex inner product gives inertia $3(r^2+|v|^2)$. For an oriented edge difference $d=n_j-n_k$, the three values of $-\bar d/d$ are the cube roots of unity, and $|d|=\sqrt3$. The spatial potential and kinetic energy are consequently

$$
 V=\tfrac32(r^2+|v|^2)-\sum_{j=0}^2|r+v\zeta^j|,
 \qquad
 T=\tfrac32\big[\dot r^2+|\dot v|^2+2\dot\phi(v\times\dot v)
                    +(r^2+|v|^2)\dot\phi^2\big],
$$

where $v\times w=\operatorname{Im}(\bar v w)$. The momentum conjugate to $\phi$ is $3[(r^2+|v|^2)\dot\phi+v\times\dot v]$. At momentum zero, eliminating $\dot\phi$ subtracts $3(v\times\dot v)^2/[2(r^2+|v|^2)]$ from the kinetic energy at $\dot\phi=0$. The reduced Lagrangian is this kinetic energy minus $V$ because the subtracted momentum times $\dot\phi$ vanishes. The inverse of its shear metric, apart from the mass factor, is $\mathrm{Id}+(iv)(iv)^T/r^2$ in real coordinates. The reduced canonical Hamiltonian is exactly

$$
 H=\tfrac16\left(p_r^2+|p_v|^2+\frac{(v\times p_v)^2}{r^2}\right)+V.
 \tag{2}
$$

Expanding each modulus at $v=0$ gives

$$
 \sum_{j=0}^2|r+v\zeta^j|
 =3r+\frac{3|v|^2}{4r}+\frac{3\operatorname{Re}(v^3)}{8r^2}
       +\frac{3|v|^4}{64r^3}+O(|v|^5).
$$

Indeed for $w=x+iy$ the first five homogeneous terms of $|1+w|$ are $1,x,y^2/2,-xy^2/2,x^2y^2/2-y^4/8$. Summing at $w=v\zeta^j/r$ uses $\sum_j\zeta^{kj}=0$ for $3\nmid k$. All expansions here are analytic for $r$ close to one and $v$ sufficiently small.

Put $B=\sqrt3(r-1)$, $q=\sqrt3 v$ and divide the respective old momenta by $\sqrt3$ to obtain $P,p$. Let $Q=|q|^2$ and $C(q)=\operatorname{Re}[(q_1+iq_2)^3]$. Expanding (2) by total phase-space degree gives

$$
 \begin{aligned}
 H&=-\tfrac32+H_2+H_3+H_4+O(5),\\
 H_2&=\tfrac12(P^2+B^2)+\tfrac12(|p|^2+\omega^2 Q),\\
 H_3&=g BQ+h C(q),\qquad g=\frac1{4\sqrt3},\qquad h=-\frac1{8\sqrt3},\\
 H_4\big|_{B=P=0}&=\tfrac16 L^2-\tfrac1{192}Q^2.
 \end{aligned} \tag{3}
$$

Here $O(k)$ means an analytic remainder vanishing to total degree $k$. The $L^2/6$ term comes from eliminating physical rotation. The cubic term $gBQ$ forces breathing even for initial data with $B=P=0$.

## Removal of cubic terms

Use $\{F,G\}=\sum(F_qG_p-F_pG_q)$ including $(B,P)$, and write $\mathcal D F=\{F,H_2\}$. For the pullback by the time-one Hamiltonian flow of a homogeneous cubic $\chi$ satisfying $\mathcal D\chi=H_3$, the degree-three term vanishes. The degree-four term is $H_4+\{H_3,\chi\}/2$ by Taylor expansion of that pullback. At degree four an additional canonical transformation removes each monomial with nonzero linear-flow frequency by division by its frequency times $i$. The retained part is the linear-flow average. The breathing and shear frequencies $1,\omega$ are incommensurate, so any resonant monomial has equal numbers of positive and negative breathing factors. Evaluating the average at $B=P=0$ therefore gives the pure shear quartic, and every other resonant term contains the breathing action $(B^2+P^2)/2$. This sets the free breathing action to zero *after* the cubic correction to the energy has been included.

**SRC-017 · SOURCE.** Grébert gives the finite-dimensional normalization theorem and the homological equation in §3. [Grébert, *Birkhoff Normal Form and Hamiltonian PDEs*, pp. 11-17](https://arxiv.org/abs/math/0604132)

For the forcing term let $D$ denote $\mathcal D$ on shear variables alone. Along the linear shear oscillator, $Q$ is a constant plus a sinusoid at $2\omega$. Thus $1+D^2$ is invertible on these quadratic polynomials, with multipliers $1$ and $1-4\omega^2=-1$. Put

$$
 T_0=-g(1+D^2)^{-1}Q,\qquad S_0=-D T_0,\qquad
 \chi_b=B S_0+P T_0 .
$$

Since $\mathcal DB=P$ and $\mathcal DP=-B$, the result is $\mathcal D\chi_b=g B Q$. In particular

$$
 \{g B Q,\chi_b\}\big|_{B=P=0}=-g^2 Q(1+D^2)^{-1}Q . \tag{4}
$$

For the purely shear cubic, let $T(a,b,c)$ be the real part of the product of the three corresponding complex numbers. Then $T(q,q,q)=C(q)$ and the solution

$$
 \chi_s=-\frac h{\omega^2}T(q,q,p)-\frac{2h}{3\omega^4}T(p,p,p)
$$

satisfies $D\chi_s=hC(q)$. Indeed $D T(q,q,p)=2T(q,p,p)-\omega^2 C(q)$ and $D T(p,p,p)=-3\omega^2 T(q,p,p)$. Each cross bracket between the two cubic terms and the other generator vanishes at $B=P=0$, since it retains a factor $B$ or $P$. In real coordinates the vector representing $T(q,q,\cdot)$ is $(q_1^2-q_2^2,-2q_1q_2)$. Its squared norm is $Q^2$ and its dot product with $T(p,p,\cdot)$ is $(q\cdot p)^2-L^2$. Thus

$$
 \{hC(q),\chi_s\}
 =-\frac{3h^2}{\omega^2}Q^2
   -\frac{6h^2}{\omega^4}\big[(q\cdot p)^2-L^2\big]. \tag{5}
$$

## Resonant average and interaction

Let angle brackets denote averaging for one full linear shear period. The shear trajectory is $q(s)=a\cos(\omega s)+b\sin(\omega s)$ with $p=\dot q$. Hence $J=\omega(|a|^2+|b|^2)/2$, $L=\omega(a\times b)$, and $Q$ has mean $J/\omega$ with squared oscillation amplitude $(J^2-L^2)/\omega^2$. It follows from $q\cdot p=\dot Q/2$ that

$$
 \langle Q^2\rangle=\frac{3J^2-L^2}{2\omega^2},\qquad
 \langle(q\cdot p)^2\rangle=\frac{J^2-L^2}{2}.
$$

Equation (4), divided by two and averaged, contributes

$$
 -\frac{g^2}{2}\left[\frac{J^2}{\omega^2}+
   \frac{J^2-L^2}{2\omega^2(1-4\omega^2)}\right]
 =-\frac{J^2+L^2}{96}.
$$

Equation (5) contributes $h^2(-15J^2+21L^2)/(4\omega^4)=(-15J^2+21L^2)/192$ after the same operation. The direct quartic in (3) averages to $(-3J^2+33L^2)/192$. Adding gives exactly (1). The normalization uses analytic time-one maps of homogeneous polynomials in a neighborhood of the equilibrium, so the remainder in the transformed spatial Hamiltonian is $O(5)$ and its vector field remainder is $O(4)$.

For the circular actions, introduce $z_k=(\sqrt\omega\,q_k+i p_k/\sqrt\omega)/\sqrt2$. The unitary combinations $(z_1\mp i z_2)/\sqrt2$ have squared moduli $I_\pm$. In these coordinates the two positive angular frequencies of the truncation are

$$
 \omega+\tfrac13 I_\pm-\tfrac34 I_\mp .
$$

Their difference is $13L/12$. Equal circular actions give a linearly polarized linear oscillator and zero frequency splitting to this order. A single occupied circular mode has positive self-shift. The calculation concerns the normal-form actions, whose relation to the original geometric coordinates includes the quadratic corrections generated above.

## Relation to the standing wave

The zero-field equilibrium is stationary. Its flow for the prescribed time $P(0)=2\pi/\sqrt8$ has a shear rotation of $\omega P(0)=\pi/2$. For this **fixed-time equilibrium flow**, (1) gives the cubic shear terms of the map in the same canonical coordinates by integrating its truncated vector field for time $P(0)$ at zero free breathing action. In particular this normal form has no quartic Hamiltonian term depending on four times the common shear phase, although the linear quarter-turn alone would allow such a term in a discrete map. Continuous-time normalization eliminates that harmonic since its continuous frequency is $4\omega\ne0$.

The return section $\dot f=0$ of a standing wave uses a nonzero field amplitude $A$ and a variable return time. At its turning point $\ddot f(0)=-4(1+r(0)^2)A$ tends to zero, and $d\mathcal H$ vanishes at the limiting equilibrium. A comparison of a family of fixed-energy return maps needs control of the field action, the change in return time, and the reduction by the field rotation there. Formula (1) computes the equilibrium spatial coefficient. Its equality to a limit of the full return-map coefficients, and nonlinear orbital stability at fixed $A\ne0$, require additional arguments. [Standing family, R-024](CP-005-standing.md) · [Return section and fixed integrals, R-025](CP-005-floquet.md)
