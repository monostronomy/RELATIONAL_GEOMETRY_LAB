# R-038 and R-039 · Confinement time at every small amplitude

**DERIVED · Q-028 and Q-029.** Let $A>0$ be a sufficiently small fixed amplitude in the standing-wave family of M-003. Let $\delta>0$ be the size of any sufficiently small centered phase-space disturbance measured from that wave's orbit under time and the two rotations. For every $\eta>0$ there is a constant $a_\eta>0$ such that the disturbance stays within $C_{A,\eta}\delta$ for
$$
 |t|\leq c_{A,\eta}\,\delta^{-N_\eta(A)},\qquad
 N_\eta(A)=\left\lfloor a_\eta A^{-2/(3+\eta)}\right\rfloor .
 \tag{1}
$$
Choose $\eta$ first. The amplitude range is sufficiently small depending on this choice. This includes exactly resonant waves, disturbances that break the triangle symmetry and disturbances that change the energy and both angular momenta. The allowed disturbance size and the time and distance constants depend on the reference amplitude. Along the rational family $A_q$ the exponent is at least a constant times $q^{1/(3+\eta)}$ for all sufficiently large denominators. [Amplitudes and rational phases](CP-007-resonance.md) · [Distance, section and finite-order dynamics](CP-006-arbitrary-order.md)

## R-038 · An elementary cutoff in the resonance order

Let $\sigma(A)\in\mathbb R^5$ be the distinct positive half-return phases in turns. For integer $k\ne0$, set $H=\|k\|_\infty$. Choose the nearest integer $l$ to $k\cdot\sigma(A)$, so $|l|\leq C H$ on a fixed small amplitude interval. Write
$$
 k\cdot\sigma(A)-l=b+dA^2+E(A),\qquad |d|\leq CH,\quad |E(A)|\leq C H A^4 .
 \tag{2}
$$
The bounds follow from the five even analytic branches and are uniform in $k,l$. At least one of $b,d$ is nonzero. Each nonzero one has magnitude at least $c H^{-3}$, by clearing its fixed denominator and bounding the other three conjugates of the algebraic integer as in R-035. [Two coefficients and their field norm](CP-006-small-divisors.md)

If $b\ne0$, the error from retaining $b$ alone is at most $C' H A^2$. If $b=0$, the error from retaining $dA^2$ alone is at most $C H A^4$. In both cases the relative error is at most $C'' H^4 A^2$. For $H\leq a A^{-1/2}$ choose the amplitude-independent $a>0$ so this is at most $1/2$. Since $A\leq1$, the two cases give
$$
 \operatorname{dist}(k\cdot\sigma(A),\mathbb Z)\geq c' A^2 H^{-3}.
 \tag{3}
$$
Thus every exact relation between distinct branches has height larger than $a A^{-1/2}$. Relations internal to repeated copies of one branch have $k=0$ and are retained in the normal form.

Take the Hamiltonian normalization degree $D=1+\lfloor (a/2)A^{-1/2}\rfloor$, decreasing the amplitude interval so $D\leq a A^{-1/2}$ and $D\geq3$. A monomial of degree at most $D$ has $H\leq D$. At each fixed amplitude the finitely many nonzero divisors stay nonzero on a neighborhood of the joint levels of the three integrals. The neighborhoods can shrink with $A$. R-034 then gives a change $O_A(\delta^{D+1})$ of the positive normalized action per iterate, and a first-exit time at least $c_A\delta^{-(D-1)}$ in both directions, also in physical time. This gives (1) with the elementary exponent $\lfloor(a/2)A^{-1/2}\rfloor$ and at least a constant times $q^{1/4}$ on the rational family. [Normal form and exit argument](CP-006-arbitrary-order.md)

## R-039 · A stronger cutoff using the subspace theorem

**SRC-022 · SOURCE.** We use Schmidt's Subspace Theorem for linearly independent algebraic linear forms on an integer lattice. If the product of their absolute values is at most a constant times a negative power of the maximum norm, all solutions lie in finitely many proper rational subspaces. [Evertse, *The Subspace Theorem*, Theorem 7.1, pp. 137-138](https://pub.math.leidenuniv.nl/~evertsejh/dio19-7.pdf)

For any $n\geq1$ and rationally independent real algebraic numbers $\alpha_1,\ldots,\alpha_n$, write $L(x)=\sum\alpha_i x_i$. For each $\eta>0$ a positive constant depending on $L,\eta$ gives
$$
 |L(x)|\geq c_{L,\eta}\|x\|_\infty^{-(n-1+\eta)}
 \quad (0\ne x\in\mathbb Z^n).
 \tag{4}
$$
Here is the reduction to the cited theorem. The case $n=1$ follows directly. For $n\geq2$, solutions of $|L(x)|<\|x\|^{-(n-1+\eta)}$ also satisfy $|L(x)x_2\cdots x_n|\leq\|x\|^{-\eta}$. The forms $L,x_2,\ldots,x_n$ are linearly independent since $\alpha_1\ne0$. The theorem places the solutions in finitely many proper rational subspaces. On a subspace of dimension $1\leq r<n$, take an integer basis for its lattice. Coordinates $y\in\mathbb Z^r$ in this basis have norms comparable to $\|x\|$. The restricted coefficients of $L$ are algebraic and rationally independent, since a rational relation would give a nonzero rational vector in the kernel of $L$. Induction in dimension $r$ gives a lower bound proportional to $\|x\|^{-(r-1+\eta)}$ there. This excludes all sufficiently large solutions of the stricter displayed inequality defining the exceptional vectors. Of the finitely many remaining nonzero vectors, each has $L(x)\ne0$. Reducing the constant gives (4) everywhere.

After clearing a fixed denominator, both $b$ and $d$ in (2) have the form $x_1+x_2\sqrt2+x_3\sqrt7$ with integer coefficients of size at most $C H$. This follows directly from the phase table, including the rational term $-l$ in $b$. The three numbers $1,\sqrt2,\sqrt7$ are rationally independent. Consequently each nonzero $b$ or $d$ has magnitude at least $c_\eta H^{-(2+\eta)}$ by (4). The two relative-error bounds used in (3) now become $C_\eta H^{3+\eta}A^2$. For $H\leq a'_\eta A^{-2/(3+\eta)}$ they are at most $1/2$ after choosing $a'_\eta$ sufficiently small. This proves the nonzero divisor bound $c'_\eta A^2 H^{-(2+\eta)}$ to that height. Using $D=1+\lfloor (a'_\eta/2)A^{-2/(3+\eta)}\rfloor$ in the preceding normal-form argument proves (1). Since $A_q^2\sim1/(8c_s q)$, the claimed growth in $q$ follows.

The result specifies how the guaranteed polynomial exponent grows as the amplitude decreases. The subspace argument supplies existence of its constant. An explicit numerical radius of guaranteed confinement and the endpoint power $A^{-2/3}$ remain undetermined.
