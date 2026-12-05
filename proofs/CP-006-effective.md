# R-036 · Stretched-exponential confinement near standing waves

**DERIVED · Q-026, partial answer to Q-018.** Fix a sufficiently small standing-wave amplitude $A>0$. Write $\sigma\in\mathbb R^5$ for its five distinct positive-sign half-return phases in turns. Suppose that, for some $\gamma>0,\ \tau\geq0$,

$$
\operatorname{dist}(k\cdot\sigma,\mathbb Z)\ \geq\
\gamma\|k\|_\infty^{-\tau}\qquad(0\ne k\in\mathbb Z^5).
\tag{1}
$$

Let $\mathcal O_A$ include all time phases and independent spatial and internal rotations of this standing wave, with velocities. There are $c,C,\delta_0>0$, depending on $A,\gamma,\tau$, such that every centered initial state of M-003 with $\operatorname{dist}(Z(0),\mathcal O_A)\leq\delta<\delta_0$, $\delta>0$, satisfies

$$
\operatorname{dist}(Z(s),\mathcal O_A)\leq C\delta
\quad\text{for all}\quad |s|\leq
\exp\!\left(c\,\delta^{-1/(2\tau+2)}\right).
\tag{2}
$$

Distance is Euclidean in full centered phase space. Initial perturbations may change the energy and both angular momenta. R-035 supplies (1) with $\tau=34$ at almost every small positive amplitude, giving exponent $1/70$ there. The constants belong to each fixed reference amplitude. All-time orbital stability remains open. [Model and orbit](CP-005-standing.md) · [Reduced return, R-030](CP-006-confinement.md) · [Small divisors, R-035](CP-006-small-divisors.md)

## Uniform analytic maps on nearby levels

Use the symplectic half-return $F_m$ of R-030 on an 18-dimensional section of the joint level $m=(\mathcal H,j_x,j_u)$. The return includes the internal sign rotation at the reference standing wave. Write $m_0$ for its level. The maps are real analytic near their continued fixed points with a common complex neighborhood after shrinking the parameter neighborhood. Indeed the local flow, the transverse time and orientation equations, and the level slices in R-030 are analytic by the analytic ordinary differential equation and implicit function theorems. The radial primitive and the flow giving the Darboux coordinates there also depend analytically on their local variables. The fixed-point equation is regular since the derivative has no eigenvalue one. These constructions give uniform complex bounds on smaller neighborhoods. The inverse return has the same properties.

Center at the continued fixed point. In a smooth symplectic frame the linear part $M_m$ is unitary on nine positive-sign complex modes by definiteness of the Krein form in R-030. Diagonalize this unitary matrix separately at each $m$. These last basis changes are uniformly bounded, together with their inverses, so the analytic bounds persist on a smaller common polydisk. Each eigenphase at $m$ is within $C|m-m_0|$ of one of the five reference phases. In the smooth frame $\|M_m-M_{m_0}\|\leq C|m-m_0|$, and for a unit eigenvector of $M_m$ with eigenvalue $\lambda$, the norm of $(M_{m_0}-\lambda) v$ bounds $\operatorname{dist}(\lambda,\operatorname{spec}M_{m_0})$ from below by unitary diagonalization. Shrink the neighborhood to separate distinct reference clusters and take local phase lifts. No smooth choice of the individual split eigenvectors is needed.

A perturbation of size $\delta$ reaches the section within bounded time with $|m-m_0|\leq C\delta$ and section coordinates of Euclidean norm at most $C\delta$. This uses transversality and compactness modulo time and the two rotations as in R-030. Rescale the section coordinates by $R=K\delta$, choosing the fixed $K$ so the initial rescaled Euclidean norm is at most $1/32$. Constant rescaling multiplies the symplectic form by a constant and preserves the symplectic map identity. Treat the positive coordinates $z_j$ and their conjugates as independent variables on the complexification. On the unit polydisk the rescaled map has the form $F(x)=Mx+P(x)$, where $M$ is diagonal of modulus one, $P$ starts in degree two, and

$$
\|P\|_1\leq\epsilon=C_0\delta,\qquad
\|P\|_r=\max_i\sum_\alpha |P_{i,\alpha}|\,r^{|\alpha|}.
\tag{3}
$$

The fixed $C_0$ follows from the uniform analytic radius and the factor $R^{|\alpha|-1}$ in every nonlinear coefficient. The norm for a scalar series is the corresponding single sum.

## Removing terms that change the total action

Let $T_\theta$ rotate every positive coordinate by $e^{i\theta}$ and each conjugate by $e^{-i\theta}$. Its quadratic Hamiltonian on the real slice is, up to a common sign and normalization, $J=\sum_j|z_j|^2/2$. A vector monomial is equivariant if its signed input count equals its output sign. Other monomials are called unbalanced. For an unbalanced monomial of degree $n\leq N$, the input phase sum minus its output phase uses at most $n+1$ signed factors. Collecting the factors by reference cluster gives $k$ with $\|k\|_\infty\leq n+1$ and nonzero sum of entries. The perturbed phase combination differs from $k\cdot\sigma$ by at most $C\delta(N+1)$. Consequently all divisors needed below have modulus at least $c\gamma(N+1)^{-\tau}$ whenever $C\delta(N+1)^{\tau+1}\leq\gamma/2$. Here $|1-e^{2\pi it}|\geq4\operatorname{dist}(t,\mathbb Z)$. Equivariant terms are retained, including all exact resonances between repeated copies.

At step $n=2,\ldots,N$, all lower degrees are already equivariant. Write $P_n^u$ for the unbalanced part of degree $n$. There is a real homogeneous Hamiltonian vector field $W$ of degree $n$ satisfying

$$
MW-W\circ M=-P_n^u,\qquad
w:=\|W\|_r\leq B(N+1)^\tau p,\qquad p=\|P\|_r.
\tag{4}
$$

To verify the Hamiltonian condition, write $M^{-1}F=\mathrm{Id}+Q$ and use the constant symplectic form $\omega$. In homogeneous degree $n-1$ the pullback identity reads $d(\iota_{Q_n}\omega)$ plus products of derivatives of lower terms equals zero. These lower terms are equivariant, so their paired contractions with $\omega$ are invariant two-forms. Subtract the circle average of the identity. The result is $d(\iota_{M^{-1}P_n^u}\omega)=0$. A closed polynomial one-form has a polynomial primitive by radial integration. The operator $W\mapsto W-M^{-1}W\circ M$ preserves unbalanced homogeneous Hamiltonian fields. It is injective there by the divisor bound and hence maps this finite dimensional space onto itself. Coefficientwise diagonal inversion gives (4) and commutes with real conjugation. The constant $B$ is independent of $n,N,\delta$.

Conjugate $F$ by the time-one flow $\Phi$ of $W$, obtaining $\Phi^{-1}F\Phi$. We give the norm estimates because the required order grows as $\delta$ shrinks. If $p,w\leq h/10$ and $r-8h>0$, on radius $r-8h$ this conjugation gives

$$
F_{\rm new}=M\,\mathrm{Id}+P-P_n^u+E,\qquad
\|E\|_{r-8h}\leq C(w^2+wp)/h.
\tag{5}
$$

In the coefficient norm, composition is bounded by substitution of scalar majorants. In particular
$\|G(V+D)-G(V)\|\leq \|G\|_r\|D\|/h$ when $\|V\|+\|D\|\leq r-h$. For each degree $d$ this follows from $d(r-h)^{d-1}\leq r^d/h$. On radius $r-2h$, the integral equation for the time-$t$ displacements of the flow of $\pm W$, $0\leq t\leq1$, maps the coefficient-norm ball of radius $w$ in continuous displacements to itself and is a contraction with ratio at most $w/h$. Subtracting the first term gives $\Phi^{\pm1}=\mathrm{Id}\pm W+O(w^2/h)$ on that radius. In $F\Phi$, substituting the shifted argument in $P$ costs at most $Cpw/h$. Substituting $F\Phi$ in the inverse flow changes its leading nonlinear term from $-W\circ M$ by at most $Cw(p+w)/h$. The loss of $8h$ covers all these substitutions. This proves (5). Since $W$ has degree $n$ and $P$ starts in degree two, the discarded products have degrees at least $\min(2n-1,n+1)=n+1$. All normalized lower degrees stay fixed. Removing a set of monomials decreases the absolute coefficient norm, giving

$$
p_{\rm new}\leq p+C_1(N+1)^{2\tau}p^2/h .
\tag{6}
$$

## Choosing the order and recovering physical time

Take $N=\lfloor\kappa\delta^{-1/(2\tau+2)}\rfloor$ and $h=1/[20(N+1)]$. The final polydisk radius exceeds $3/5$. Choose $\kappa>0$ small enough, with $A,\gamma,\tau,C_0$ fixed, that $4C_1N(N+1)^{2\tau}\epsilon/h\leq1$ for all small $\delta$. Under $p\leq2\epsilon$, both $p,w\leq h/10$ hold for small $\delta$, because $\epsilon(N+1)^{\tau+1}=O(\sqrt{\delta})$. The same estimate gives the nearby-level divisor condition. Summing (6) inductively over the steps yields $p\leq2\epsilon$. The total displacement of the coordinate changes and their inverses on a fixed smaller polydisk is at most $CN(N+1)^\tau\epsilon=O(\sqrt{\delta})$ in rescaled coordinates. Indeed each map moves points by at most $w$, so on a polydisk of radius $1/3$ all partial compositions and their inverses remain in the available domains. In the fixed real dimension this displacement is also $o(1)$ in Euclidean norm.

Write $G$ for the normalized map. Symplecticity gives

$$
J\circ G-J=O(|x|^{N+2}).
$$

In detail, equivariance through degree $N$ gives $X_J\circ G-DG\,X_J=O(|x|^{N+1})$ by differentiation of the circle action. Pair this difference with $DG$ using $\omega$ and $G^*\omega=\omega$ to obtain the same order for $d(J\circ G-J)$. The constant vanishes at the fixed point. Also $\|J\circ G-J\|_{1/2}$ is bounded independently of $N$ by (3), (6) and the quadratic formula for $J$. Its tail estimate gives $|J(Gx)-J(x)|\leq C2^{-N}$ when $\|x\|_\infty\leq1/4$.

The starting normalized real Euclidean norm is at most $1/8$ for small $\delta$. A first crossing of radius $1/4$ requires an increase of $J$ bounded below by a positive constant. The last increment is controlled at the previous point like all the others. Hence at least $c'2^N$ positive iterates stay inside this radius. The same construction for $F_m^{-1}$, with the negated phases, gives the backward bound. Undoing the coordinates yields section size $O(\delta)$ about the continued fixed point, itself $O(\delta)$ from the reference. The elapsed times between successive crossings are bounded above and bounded away from zero near this fixed point. Thus $c'2^N$ crossings cover physical time at least a constant times $2^N$. Smooth dependence on each bounded interval between crossings keeps the original trajectory within $C\delta$ modulo time phase and both rotations. Shrinking $c$ in (2) absorbs the bounded initial passage, the integer part of $N$, and the return-time constants.
