# R-027 · The standing wave shifts the shear phase past a quarter turn

**DERIVED · Partial result for Q-018.** Let $A=f(0)$ be the signed amplitude of the small periodic standing wave of M-003, with initial radius tuned as in R-024. Let $\lambda(A)=\exp(2\pi i\mu(A))$ be the common shear multiplier near $+i$ for return over one full field period. Choose the continuous phase in turns with $\mu(0)=1/4$. Then

$$
\boxed{\displaystyle \mu(A)=\frac14+\frac{1555}{42408}A^2+O(A^4).}
$$

Thus for every sufficiently small nonzero amplitude the shear makes more than a quarter turn per field period. Its two polarizations remain in exact $1:1$ resonance. The additional $1:4$ resonance at zero amplitude is lifted, with $|\lambda(A)^4-1|=8\pi(1555/42408)A^2+O(A^4)$. This determines a linear frequency difference. Nonlinear orbital stability of the standing wave remains open. [Wave and amplitude convention](CP-005-standing.md) · [Full spectrum and shear multiplicity](CP-005-floquet.md#r-026--the-shear-modes-stay-in-exact-resonance)

## The coupled shear equations

Use the three equilateral directions $n_i=(\cos\theta_i,\sin\theta_i)$ with $\theta_i=2\pi(i-1)/3$. The background sites are $x_i=r n_i$, $x_4=0$, with internal field $u_i=e_i f\xi$, $e=(1,1,1,-3)/\sqrt{12}$ and $\xi$ a fixed unit polarization. The coordinates below use fixed axes, so the time dependence of the radius does not enter their kinetic metric.

Take $q,h,w\in\mathbb R^2$. They describe a shear, a displacement of the outer centroid, and an outer-label internal mode parallel to $\xi$. Put

$$
T(q)=\begin{pmatrix}q_1&-q_2\\-q_2&-q_1\end{pmatrix},\qquad
\delta x_i= h/\sqrt{12}+T(q)n_i/\sqrt3,\quad
\delta x_4=-3h/\sqrt{12},\qquad
\delta u_i=\sqrt{2/3}\,(w\cdot n_i)\xi,\quad \delta u_4=0
$$

for outer indices $i\leq3$. The identities $\sum n_i=0$, $\sum n_i n_i^\top=(3/2)\mathrm{Id}$ and $n_i^\top T(q)n_i=q\cdot n_i$ give squared configuration norm $|q|^2+|h|^2+|w|^2$. Each of the two scalar triples $z=(q_k,h_k,w_k)^\top$ satisfies the same physical-time system $\ddot z+Kz=0$, where

$$
K=\begin{pmatrix}
1-1/(2r)+4f^2/3&0&2\sqrt{2/3}\,rf\\
0&1+16f^2/3&4\sqrt{2/3}\,rf\\
2\sqrt{2/3}\,rf&4\sqrt{2/3}\,rf&4+10r^2
\end{pmatrix}.
$$

To verify this restriction of the Hamiltonian Hessian, the width term in $V$ contributes $-|q|^2/(2r)$ to the spatial second variation. This follows by substituting $rM=T(q)/\sqrt3$ in the three-edge calculation for $D^2V$. The inertia contributes $|q|^2+|h|^2$. The squared field differences vanish on outer edges and equal $4f^2/3$ on spokes. Multiplying by the sum of squared spatial spoke variations adds $(4f^2/3)(|q|^2+4|h|^2)$. The outer-sum-zero eigenvalue of the scalar internal Laplacian is $4+10r^2$. [Three-edge Hessian and graph eigenspaces](CP-005-amplitude.md)

The mixed spatial and internal bilinear derivative is

$$
2\sum_{i=1}^3 (r n_i\cdot(\delta x_i-\delta x_4))
  \bigl((2f/\sqrt3)\xi\cdot\delta u_i\bigr)
 =2\sqrt{2/3}\,rf\,(q+2h)\cdot w .
$$

These directions decouple from the remaining variations. The spatial Hessian is orthogonal across shifts, shears, dilation and rotation by the three-edge formula and the equal spoke weights. The mixed derivative with the collective internal label mode is zero for shifts and shears because their three projected spoke variations sum to zero. The projected variations of a dilation are equal across spokes and those of a rotation vanish, so neither couples to $w$. Perpendicular internal polarization gives zero mixed derivative, and the internal Laplacian preserves each scalar label eigenspace. Thus $K$ includes every mode coupled linearly to the shear.

## Phase perturbation over the full field period

Use $\tau=\Omega(A)s$ and write a prime for $d/d\tau$. R-024 gives the uniform expansions

$$
r=1+A^2 R+O(A^4),\quad R=-2/3+(2/93)\cos2\tau,\qquad
f=A\cos\tau+O(A^3),\qquad
\Omega^2=8+\sigma A^2+O(A^4),\quad \sigma=-488/93 .
$$

The phase stiffness is $K/\Omega^2$. At $A=0$ the three phase frequencies in one triple are $\nu=1/4$, $1/\sqrt8$ and $\gamma=\sqrt7/2$. The positive shear multiplier is simple in this triple. The other triple provides its identical copy. The coefficients, period and monodromy depend analytically on $A$. The simple root of the characteristic polynomial gives an analytic multiplier and a local analytic choice of phase $\mu$ near $\nu$. R-025 gives $|\lambda|=1$. Replacing $A$ by $-A$ changes the sign of $f$ and conjugates $K$ by $\operatorname{diag}(1,1,-1)$, so $\mu$ is even.

Use a complex Floquet solution $z=e^{i\mu\tau}(Q,H,B)^\top$ with $2\pi$-periodic factors, normalizing the mean of $Q$ to one. This follows by evolving an analytic eigenvector from one period to the next. The mean is nonzero near its value one at $A=0$. The same sign conjugacy now makes $Q,H$ even and $B$ odd in $A$. In particular $Q=1+O(A^2)$, $H=O(A^2)$, $B=A B_1+O(A^3)$. Write $\mu=\nu+\mu_2 A^2+O(A^4)$. In these variables derivatives act on the periodic factors as $\partial_\tau+i\mu$.

The diagonal shear stiffness in phase is $\nu^2+A^2 S(\tau)+O(A^4)$ with

$$
S=\frac{R}{16}+\frac{\cos^2\tau}{6}-\frac{\sigma}{128},
\qquad \langle S\rangle=-\frac1{24}+\frac1{12}+\frac{61}{1488}=\frac{41}{496},
$$

where brackets denote the mean over one full period. The last term of $S$ accounts for the change in that period. The shear-field coupling in phase equals $A b\cos\tau+O(A^3)$ with $b=\sqrt{2/3}/4$. The field equation at first order is

$$
\big[(\partial_\tau+i\nu)^2+\gamma^2\big]B_1=-b\cos\tau .
$$

No homogeneous solution is $2\pi$-periodic because $\pm\gamma-\nu$ are nonintegers. The shifted frequencies $\nu+1=5/4$ and $\nu-1=-3/4$ therefore give

$$
B_1=-\frac b2\left(
\frac{e^{i\tau}}{\gamma^2-(\nu+1)^2}
+\frac{e^{-i\tau}}{\gamma^2-(\nu-1)^2}\right).
$$

The outer-centroid mode $H$ has no direct coupling to $Q$. Its response begins at order $A^2$, so its feedback cannot enter the shear equation at this order. The same holds for the order-$A^2$ change of the field's own diagonal stiffness acting on $B=O(A)$.

Average the order-$A^2$ shear equation. The derivative terms of the periodic correction to $Q$ have zero mean. The change of carrier frequency contributes $-2\nu\mu_2$, giving

$$
\begin{aligned}
2\nu\mu_2
 &=\langle S\rangle+b\langle \cos\tau\,B_1\rangle\\
 &=\frac{41}{496}-\frac{1}{96}\left(\frac{16}{3}+\frac{16}{19}\right)
 =\frac{41}{496}-\frac{11}{171}=\frac{1555}{84816}.
\end{aligned}
$$

Since $2\nu=1/2$, this proves the stated coefficient. Analyticity and evenness justify the $O(A^4)$ remainder. The indirect field response has the opposite sign to the direct stiffness correction. Both enter the measured return phase. In physical time the corresponding continuous choice of angular exponent is $\Omega\mu=\sqrt8[1/4-(961/21204)A^2+O(A^4)]$.
