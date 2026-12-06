# R-041D · Following the standing wave for 99.9 time units

**DERIVED · Q-031.** In M-003 at amplitude $A=1/50$, let $\delta\le10^{-6}$ be the ordinary centered phase-space distance of an initial state from any chosen phase of the standing wave. Compare the two trajectories at the same elapsed model time $s$. With both orientations fixed, their distance is at most $100\delta$ for $|s|\le99.9$, covering more than 44 field periods in either direction. If a spatial rotation of the reference is allowed at each comparison time, the distance is at most $87\delta$ for $|s|\le150$. Time phase and internal polarization stay fixed in both conclusions. The earlier fixed-orientation guarantee was eight units. A spatial spin defeats this guarantee for some disturbances by time 99.99. [Wave and earlier bound](CP-007A-wave.md) · [Upper obstruction](CP-007B-spin.md)

## Reference orbit and coordinates

Write $X$ for the three unit equilateral spatial vertices and their center, so $\|X\|=\sqrt3$. The reference positions and internal fields are $rX$ and $u_*=e f\xi$, where $e=(1,1,1,-3)/\sqrt{12}$, $\xi$ is a fixed internal unit vector, and $f=Ah$. All norms below are product Euclidean or their induced operator norms. By R-041B, with $c=1/1875$ and $m=1-c$, we have $m\le r\le1$, $|h|\le1$. The first quarter duration is $T<0.556$. At each quarter endpoint $r'=0$ by reflection. Since $r''=1-r-crh^2$, we have $|r''|\le c$, $|r'|\le cT/2<0.00015$ and $\max r-\min r\le cT^2/4<0.000042$. The last two claims follow by integrating $|r'|\le c\min(s,T-s)$ within a quarter, and all quarters repeat the same range by reflection. [Shooting bracket and quarter-period bounds](CP-007A-wave.md#r-041b--an-explicit-shooting-bracket)

Let $J$ denote a spatial quarter turn, $n=JX/\sqrt3$, and let $R_\theta$ denote the spatial rotation of angle $\theta$. Write $d_0,v_0$ for the initial spatial position and velocity errors and $z_0=\langle n,d_0\rangle$, $p_0=\langle n,v_0\rangle$. Set $a^2=z_0^2+p_0^2$ and $b^2=\delta^2-a^2$. Then $b$ is the initial norm of the orthogonal complement of these two spatial coordinates, including all internal coordinates. Subscripts 0 on $r,r'$ refer to the chosen initial phase.

Prescribe a rotating frame by
$$
 \theta(0)=\frac{z_0}{\sqrt3 r_0},\qquad
 \omega(s)=\theta'(s)=\frac{r_0p_0-r'_0z_0}{\sqrt3\,r(s)^2}.
 \tag{1}
$$
It follows that $|\omega|<0.58\delta$ for $\delta>0$ and $\omega'=-2(r'/r)\omega$. The quantities $\sqrt3 r\theta$ and $\sqrt3(r'\theta+r\omega)$ solve the exact rotation variational block with initial coordinates $(z_0,p_0)$. In the rotating frame form the residual
$$
 y=R_{-\theta}x-rX,\qquad g=u-u_*,\qquad D=\|(y,g,y',g')\|.
$$
The initial residual differs from the orthogonal projection of the full initial error to the complement by at most $2\delta^2$. Indeed $|\theta(0)|<0.58\delta$, $\|R_\phi-I\|\le|\phi|$ and $\|R_\phi-I-\phi J\|\le\phi^2/2$ by integration. The initial position discrepancy is at most $\sqrt3\,\theta(0)^2/2+|\theta(0)|\delta<0.88\delta^2$. For velocity the linear tangential term cancels by (1). The remaining error is bounded by $\sqrt3|r'_0|\theta(0)^2/2+|\theta(0)|\delta+|\omega(0)|\,|y(0)|<1.17\delta^2$, using $|y(0)|\le\delta+0.88\delta^2$. The two internal errors require no change of coordinates. The case $\delta=0$ follows throughout by uniqueness.

## Linear growth outside spatial rotation

The full symmetric reference stiffness splits off the one-dimensional spatial rotation direction $n$. Its complement obeys the exact oscillator blocks from R-027 and R-033. Let $\Omega$ be diagonal in their orthonormal modal coordinates, with entries equal to the positive equilibrium frequencies $1/\sqrt2,1,\sqrt8,\sqrt{14}$, repeated as needed. For a complementary position and velocity $(q,v)$ put
$$
 N^2=\|\Omega^{1/2}q\|^2+\|\Omega^{-1/2}v\|^2 .
$$
For $q''=-K(s)q$, differentiating gives $|(\log N)'|\le\frac12\|\Omega^{-1/2}(K-\Omega^2)\Omega^{-1/2}\|$ for nonzero initial states. The antisymmetric part of the first-order evolution in these variables preserves $N$. [Shear and centroid blocks](CP-006-detuning.md) · [Breathing and internal field blocks](CP-006-other-phases.md)

In this weighted stiffness difference, every diagonal entry has magnitude below $0.00286$. The estimates for the shear, centroid, and outer field are respectively $\sqrt2(c/(2m)+4A^2/3)$, $16A^2/3$ and $20c/\sqrt{14}$. The breathing and collective field bounds are $4A^2/3$ and $8c/\sqrt8$. The mixed entries in each shear-centroid-field triple form a row and its transpose coupling the two spatial coordinates to the field. Their operator norm is the Euclidean length of the row, at most
$$
 |f|\sqrt{\frac{8/3}{(1/\sqrt2)\sqrt{14}}+\frac{32/3}{\sqrt{14}}}\le1.97|f|.
$$
The breathing/collective coupling has norm at most $8|f|/(\sqrt3\,8^{1/4})\le2.747|f|$. The other blocks have no mixed entries. Orthogonality of the blocks gives the largest of these bounds.

For an arbitrary initial phase and a time interval of length $\tau$, one has $\int|h|\,ds\le0.637\tau+0.407$. In the first quarter $h$ is nonnegative and bounded above by $\cos(ks)$ up to its zero, where $k=2\sqrt{1+m^2}$, by the Wronskian comparison of R-041B. Its integral is at most $1/k$. Reflection gives $|h|$ period $2T$ and mean at most $1/(kT)\le(2/\pi)\sqrt{2/(1+m^2)}<0.637$. Split the interval into whole periods and a remainder shorter than $1.12$ on which $|h|\le1$. Thus the growth of $N$ over this interval, in either direction, is bounded by $\exp(0.0112+\gamma\tau)$, where $\gamma=0.019$.

Let $P_+$ denote orthogonal projection in phase space off $n$ in the spatial position and velocity. Converting the $N$ bound back to the ordinary norm costs at most $\sqrt{14}$ for general initial states and $28^{1/4}$ for data in velocity alone. Indeed the largest conversion factor each way is $14^{1/4}$, and a pure velocity input costs at most $2^{1/4}$ going into $N$. The ordinary complementary linear propagator is consequently bounded by $3.8e^{\gamma\tau}$, or by $2.34e^{\gamma\tau}$ for a velocity input. The second bound estimates the contribution of an acceleration in variation of constants.

## The nonlinear remainder in the rotating frame

Use elapsed time magnitude $\tau=|s|$. Bootstrap $D\le5e^{\gamma\tau}\delta$ up to time 150, which implies $D<10^{-4}$. The entire segment from $rX$ to $rX+y$ lies in the open triangle chamber. Each of its outer triangles contains the disk of radius $r/2-10^{-4}$ centered at zero, by the support-function estimate of R-041C, and its fourth site is closer than $10^{-4}$ to zero. Its outer lengths exceed $1.73$.

Subtract the reference equations after rotating the spatial variables. The nonlinear force is the Taylor remainder of the M-003 force in $(y,g)$ about $(rX,u_*)$, plus the spatial acceleration
$$
 -2\omega Jy'-\omega'Jy+\omega^2(rX+y).
$$
The reference term $-(2\omega r'+\omega'r)JX$ cancels by (1). The displayed acceleration has norm at most $1.17\delta D+0.59\delta^2$.

Here are bounds for the Taylor remainder. Let $Y=|y|$, $U=|g|$. For a centered four-label configuration, the edge-difference map has norm 2 and each individual difference has norm at most $\sqrt2$ times the configuration norm. For the three outer edges the map has norm $\sqrt3$. Write $x_e^*,u_e^*$ for the reference edge differences and $y_e,g_e$ for their increments. Each reference spatial length is at most $\sqrt3$ and each field difference has length below $0.024$. On a spatial edge the field coupling contributes the terms $x_e^*|g_e|^2+2y_e(u_e^*\cdot g_e)+y_e|g_e|^2$ up to overall sign. The internal edge contribution interchanges spatial and field variables. The perimeter part has spatial remainder at most $1.24Y^2$. Indeed the derivative of the edge norm Hessian is bounded by $3/1.73^2$, the change in an individual edge by $\sqrt2Y$, and the triangular incidence factors give $3/\sqrt3$ including the perimeter coefficient. Integration of the Hessian difference gives the factor $1/2$. Combining these bounds, the spatial and internal force remainders respectively have norms at most
$$
 \begin{aligned}
  &1.24Y^2+4\sqrt6\,U^2+8\sqrt2(0.024)YU+8YU^2,\\
  &4\sqrt2(0.024)Y^2+8\sqrt6\,YU+8Y^2U .
 \end{aligned}
$$
Their sum is at most $21D^2$, using $2YU\le Y^2+U^2$ and $D<10^{-4}$. Including the frame acceleration gives a total forcing norm at most $540e^{2\gamma\tau}\delta^2$. Write $P=\|P_+(y,g,y',g')\|$. Variation of constants, the initial residual bound and the complement estimates give
$$
 P\le 3.8 e^{\gamma\tau}(b+2\delta^2)
      +2.34(540)e^{\gamma\tau}\frac{e^{\gamma\tau}-1}{\gamma}\delta^2 .
 \tag{2}
$$

To estimate the remaining position coordinate $\zeta=\langle n,y\rangle$, use the exact conserved spatial angular momentum $\ell=\langle Jx,\dot x\rangle$. Initially $\ell=3r^2\omega+\chi$ with $\chi=\langle Jd_0,v_0\rangle$, $|\chi|\le\delta^2/2$, and $3r^2\omega$ is constant. In frame coordinates this yields
$$
 \sqrt3(r\zeta'-r'\zeta)=
 \chi-\langle Jy,y'\rangle-\omega(2r\langle X,y\rangle+|y|^2).
$$
Since $|\langle Jy,y'\rangle|\le D^2/2$, the bootstrap gives $|\zeta'-(r'/r)\zeta|\le13.4 e^{2\gamma\tau}\delta^2$. Integrating the equation for $\zeta/r$, using $|\zeta(0)|\le2\delta^2$ and $r/m\le1.001$, gives
$$
 |\zeta|\le Z=1.001\left(2+13.4\frac{e^{2\gamma\tau}-1}{2\gamma}\right)\delta^2,\qquad
 |\zeta'|\le0.000151Z+13.4 e^{2\gamma\tau}\delta^2. \tag{3}
$$
For $\tau\le150$, (2) gives $P<4.89e^{\gamma\tau}\delta$ and (3) gives $|\zeta|+|\zeta'|<0.008e^{\gamma\tau}\delta$. Thus $D<4.9e^{\gamma\tau}\delta$, strictly closing the bootstrap. The initial inequality is strict, and boundedness inside the smooth chamber extends the solution across the full interval. The estimates apply in both directions because the integral bounds use the absolute elapsed time.

At any such time rotate the reference spatial positions and velocities by $R_\theta$. The actual velocity has the additional term $\omega J(rX+y)$ in frame coordinates. Its norm is less than $1.01\delta$, so the distance after this orientation adjustment is at most $(4.9e^{0.019(150)}+1.01)\delta<87\delta$. This statement makes a comparison at each time with an allowed spatial orientation.

## Restoring the fixed orientation

For $\tau\le99.9$, (2) and (3) give $P\le25.5 b+2.56\delta$ and $|\zeta|+|\zeta'|<0.017\delta$. Put $I=\int_0^s r(v)^{-2}\,dv$, with its sign for backward time. The linear tangential position and velocity in (1) are obtained from $(z_0,p_0)$ by the matrix
$$
 F=\begin{pmatrix}A_0&B_0\\(r'/r)A_0-r'_0/r&(r'/r)B_0+r_0/r\end{pmatrix},\qquad
 A_0=r/r_0-r r'_0 I,\quad B_0=r r_0 I .
$$
The radial oscillation bound implies $|B_0|\le(1+0.000042/m)^2\tau<1.000085\,\tau$ for positive $\tau$. Each diagonal entry has magnitude below $1.016$, and the lower left entry has magnitude below $0.00031$. These estimates use $|r'|\le0.00015$ and $|I|\le\tau/m^2$. The Frobenius norm then gives $\|F\|<99.92$ throughout this interval.

To calculate the actual fixed-orientation error, apply the same instantaneous $R_{-\theta}$ to both spatial states, including their velocities, which preserves their distance. Their position difference becomes $y+r(X-R_{-\theta}X)$ and their velocity difference is $y'+\omega J(rX+y)+r'(X-R_{-\theta}X)$. Up to a total error of at most
$$
 (\sqrt3/2)\sqrt{r^2+(r')^2}\,\theta^2+|\omega|\,|y| < 0.0031\delta ,
$$
these are $(y,y')$ plus the tangential pair $F(z_0,p_0)$ along $n$. Here $|\theta|<59\delta$ by (1). The orthogonality of the complementary coordinates gives a total error at most
$$
 \sqrt{(99.92a)^2+(25.5b+2.56\delta)^2}+0.021\delta .
$$
For $a^2+b^2=\delta^2$ and $R>C>0$, completing the square in $b$ bounds $\sqrt{R^2a^2+(Cb+E\delta)^2}$ by $R\delta\sqrt{1+E^2/(R^2-C^2)}$. With $R=99.92$, $C=25.5$, $E=2.56$, the last display is less than $100\delta$. This proves the fixed-orientation claim.

**Scope.** These estimates give a baseline for distinguishing errors caused by rotation from changes in the underlying oscillation. At the same amplitude, Q-018 still asks whether a general disturbance stays close to the orbit for all time. The linear estimates use the classical logarithmic-norm method, and the nonlinear angular estimate uses the exact M-003 angular momentum. [Logarithmic norm, Soderlind (2006)](https://doi.org/10.1007/s10543-006-0069-9) · [Independent review and arithmetic](../reviews/CP-007B.md)
