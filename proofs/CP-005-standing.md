# R-024 · A standing wave with periodic geometry

**DERIVED · Q-016.** In the real-polarized equilateral subsystem of [R-017](../models/M-003.md#r-017--a-field-that-moves-the-sites-in-time), there is a family of exact periodic solutions for all sufficiently small nonzero field amplitudes $A$. The outer triangle's radius oscillates with half the field period. Its shape stays equilateral, with a fourth site at its center. Writing $s$ for time and $\tau=\Omega(A)s$ for phase, the radius, scalar field and angular frequency satisfy

$$
\begin{aligned}
r(s)&=1+A^2\left(-\tfrac23+\tfrac{2}{93}\cos2\tau\right)+O(A^4),\\
f(s)&=A\cos\tau+\tfrac{A^3}{744}(\cos3\tau-\cos\tau)+O(A^5),\\
\Omega(A)&=\sqrt8\left(1-\tfrac{61}{186}A^2+O(A^4)\right).
\end{aligned}
$$

The remainders for the two trajectories are uniform in phase. The required initial radius is $1-(20/31)A^2+O(A^4)$ when $f(0)=A$ and both velocities vanish. Periodicity for the radius-one initial data in R-017 and stability of these standing waves are separate questions.

## Constructing a periodic orbit

For the three outer sites take $x_i=r n_i$ with unit vectors $n_i$ spaced by $2\pi/3$, and set $x_4=0$. For all four labels set $u_i=e_i f\xi$, where $e=(1,1,1,-3)/\sqrt{12}$ and $\xi$ is a fixed internal unit vector. R-017 gives the invariant equations for $r>0$,

$$
\ddot r+r=1-\tfrac43rf^2,\qquad
\ddot f+4(1+r^2)f=0 .
$$

Set $\epsilon=A^2$ and write $f=A h$. Give the normalized equations initial data $r(0)=p$, $h(0)=1$, $\dot r(0)=\dot h(0)=0$. The right sides are polynomial in the state and $\epsilon$, so the solution depends analytically on initial data, time and parameter near every compact interval of the reference solution. At $\epsilon=0$, $r(s)=1+(p-1)\cos s$. At $p=1$ this gives $h(s)=\cos(\sqrt8\,s)$.

Let $T_0=\pi/(2\sqrt8)$. We seek $p,T$ near $1,T_0$ such that $\dot r(T)=h(T)=0$. The derivative of this pair of quantities with respect to $(p,T)$ at $(1,T_0,0)$ is

$$
\begin{pmatrix}-\sin T_0&0\\ \partial_p h(T_0)&-\sqrt8\end{pmatrix}.
$$

Both diagonal entries are nonzero. The analytic implicit function theorem therefore gives $p(\epsilon)$ and $T(\epsilon)>0$ satisfying the two conditions. At $T$ the radius is even under time reversal about $T$, and $h$ is odd: the reflected pair $(r(2T-s),-h(2T-s))$ solves the same equations and matches both values and velocities at $s=T$. Uniqueness gives $r(2T)=p$, $h(2T)=-1$, with both velocities zero. Uniqueness and the symmetry $h\mapsto-h$ now give

$$
r(s+2T)=r(s),\qquad h(s+2T)=-h(s).
$$

The resulting exact solution extends periodically to all time. The radius is uniformly close to one for small $|A|$, so all four labels stay distinct and the construction solves the full M-003 equations within this invariant subsystem.

## Radius and frequency corrections

Set $\Omega=\pi/(2T)$ so one full period has phase length $2\pi$. With primes denoting phase derivatives, expand the exact analytic family in $\epsilon$,

$$
r=1+\epsilon R+O(\epsilon^2),\quad
h=\cos\tau+\epsilon B+O(\epsilon^2),\quad
\Omega^2=8+\epsilon\sigma+O(\epsilon^2).
$$

The radius equation to first order gives $8R''+R=-(2/3)(1+\cos2\tau)$. Its unique $\pi$-periodic solution is $R=-2/3+(2/93)\cos2\tau$, because neither homogeneous solution has period $\pi$. The two turning points $\tau=0$ and $\tau=\pi/2$ differ in radius by $(4/93)A^2+O(A^4)$.

The first-order field equation is $8(B''+B)=(\sigma-8R)\cos\tau$. Integrating against $\cos\tau$ over a full cycle, the left side vanishes by periodic integration by parts. Since $\cos2\tau\cos\tau=(\cos3\tau+\cos\tau)/2$, the resonant coefficient vanishes exactly for $\sigma=8(-2/3+1/93)=-488/93$. Taking the positive square root gives the frequency above. The remaining forcing gives $B''+B=-(1/93)\cos3\tau$. Initial normalization gives $B(0)=B'(0)=0$, hence $B=(\cos3\tau-\cos\tau)/744$. Analytic dependence on the compact phase interval and exact periodicity justify the uniform remainders. The nonzero first Fourier mode of $f$ and second Fourier mode of the $\pi$-periodic $r$ give fundamental phase periods $2\pi$ and $\pi$, respectively, for sufficiently small $A\ne0$.

**SRC-015 · SOURCE.** Time reversal and families of symmetric periodic orbits near equilibrium have a classical general theory. Devaney treats mechanical time reversal in Section I and the reversible Liapounov theorem in Section VIII. The two turning-point equations above establish existence and determine the period correction for the specific M-003 coupling. [Robert L. Devaney, *Reversible Diffeomorphisms and Flows* (1976)](https://doi.org/10.1090/S0002-9947-1976-0402815-3)
