# R-037 · What the triangle symmetry permits at rational shear phase

**DERIVED · Q-027, partial.** Consider the four-site M-003 standing wave and the compensated half-period return at its own energy and zero spins. Near zero amplitude its double shear phase in turns is $\sigma_s(A)=1/8+c_s A^2+O(A^4)$ with $c_s=1555/84816>0$. Analyticity gives $\sigma'_s(A)=2c_s A+O(A^3)$. For every sufficiently large integer $q\equiv7\pmod8$ there is therefore a unique small $A_q>0$ with
$$
\sigma_s(A_q)=\frac{p}{q},\qquad p=\frac{q+1}{8},\qquad A_q^2=(8c_s q)^{-1}+O(q^{-2}).
$$
Indeed the analytic function of $A^2$ has nonzero derivative at zero and $p/q-1/8=1/(8q)$. Since $8p-q=1$, this fraction is in lowest terms. [Shear phase and symmetry](CP-006-detuning.md) · [Reduced return map](CP-006-confinement.md)

At $A_q$, the first **pure shear** resonant scalar Hamiltonian terms which can change the total shear action have degree $q$. Terms of this degree exist under both triangle symmetry and time reversal. Their coefficients in the physical return map are undetermined by the known quartic coefficients. The result concerns the restriction of a homogeneous polynomial to shear coordinates. Other modes can be forced even when they are initially at rest.

## Selection by degree and symmetry

Choose circular positive-frequency shear variables $u,v$, normalized so that $J=|u|^2+|v|^2$ generates their common phase up to sign. A triangle rotation acts with opposite nontrivial cube-root weights on $u,v$, and reflection interchanges them. On this block the linear half-return $M$ multiplies both by the same primitive $q$th root, or its conjugate under the opposite frequency convention. [Circular variables](CP-006-shear.md) · [Symmetry on the finite-amplitude shear block](CP-006-section.md)

For a monomial in $u,v,\bar u,\bar v$, write $m$ for the number of unbarred factors minus the number of barred factors. The bracket with $J$ is proportional to $im$ times this monomial. Invariance under $M$ requires $q\mid m$. If $m\ne0$, the degree is at least $q$. At degree $q$ the term is holomorphic or antiholomorphic. A holomorphic monomial $u^a v^{q-a}$ is invariant under triangle rotation precisely when $2a-q\equiv0\pmod3$. Reflection replaces $a$ by $q-a$. Since $q$ is odd, none is fixed. An independent complex basis of holomorphic invariants is thus
$$
 B_a=u^a v^{q-a}+u^{q-a}v^a,\qquad
 0\leq a<q/2,\quad 3\mid(q-2a).
$$
The positive differences $q-2a$ are exactly the odd multiples of three at most $q$. Their number is $h=\lfloor(q+3)/6\rfloor$. The real action-changing space has dimension $2h$ and consists of $2\operatorname{Re}\sum c_a B_a$, with complex $c_a$. For example, at denominator seven the holomorphic degree-seven subspace is spanned by $u^2v^5+u^5v^2$. Existence of small physical waves was asserted only for sufficiently large denominators.

Time reversal at a zero-spin turning point is an anti-symplectic involution reversing the return and commuting with triangle permutations and their accompanying spatial isometries. On the shear modes, in a Cartesian basis for the real triangle representation, its antilinear action is conjugation times a common unit scalar. Indeed the product with componentwise conjugation is a complex-linear intertwiner on the irreducible shear representation, and the involution squares to the identity. A common rephasing absorbs the scalar. In circular coordinates reversal then sends $(u,v)$ to $(\bar v,\bar u)$. It takes $B_a$ to $\bar B_a$, so a reversal-invariant real generating Hamiltonian has real $c_a$. The $h$ real parts remain allowed. In particular $h\geq1$ on the sequence.

**SRC-021 · SOURCE.** Boij and Geramita give the invariant ring for these opposite weights and the swapping reflection in Theorem 2.1 on p. 603. Its degree-two and degree-three generators for the triangle are $uv$ and $u^3+v^3$. The count above follows directly from the monomials. [*Notes on Diagonal Coinvariants of the Dihedral Group*](https://doi.org/10.4153/CMB-2010-066-7)

## What lower Taylor coefficients can determine

**FAIL-006 · Inferring a physical resonance coefficient from the lower return-map terms.** In the class of analytic symplectic maps with these linear symmetries, fixing the lower jets still permits an arbitrary value of the first allowed component. To see this, take any triangle-equivariant reversible symplectic germ $F=Mx+O(|x|^2)$ with the stated linear actions in these coordinates. Let $H=2\operatorname{Re}\sum c_a B_a$ with real $c_a$, and let $S$ be the local time-one flow of $\epsilon H/2$. The map $F_\epsilon=S\circ F\circ S$ is symplectic and triangle-equivariant. For reversal $T$, anti-symplecticity and $H\circ T=H$ give $TST=S^{-1}$. Thus $TF_\epsilon T=F_\epsilon^{-1}$.

The vector field $X_H$ starts at degree $q-1$, and $X_H(Mx)=M X_H(x)$ by symplecticity and $H\circ M=H$. Expanding the two compositions gives
$$
 F_\epsilon(x)-F(x)=\epsilon M X_H(x)+O(|x|^q).
$$
The two maps agree through degree $q-2$. In a common lower-order normalization tangent to the identity, the first difference is unchanged. Its degree-$q$ generating Hamiltonian is already resonant, so projection onto the resonant part retains it. An explicit starting example is $F=M\circ\Phi_{aJ^2+bL^2}^1$, with $L=|u|^2-|v|^2$. Its nonlinear generator preserves $J$, for any specified quartic coefficients $a,b$. The sandwich adds the chosen resonant component while keeping that quartic. The same construction extends by taking a direct product with the spectator linear modes.

These comparison maps establish the limitation of a finite jet and the given symmetries. Finding the actual coefficient requires the degree-$(q-1)$ map jet, including contributions generated through mixed modes. A nonzero coefficient would allow a local exchange of action. Exhibiting an orbit escaping a fixed neighborhood requires control beyond that one term.
