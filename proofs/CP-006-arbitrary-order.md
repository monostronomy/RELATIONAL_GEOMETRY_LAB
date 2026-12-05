# R-034 · Confinement to any prescribed polynomial time

**DERIVED · Q-024, partial answer to Q-018.** Use the full centered dynamics, orbit distance and perturbation size $\delta$ of R-030. There is an amplitude interval $0<A<A_0$ and a countable exceptional subset $E$ with the following property. Fix $A$ outside $E$. For each integer $N\geq1$ there are positive $c,C,\delta_0$, depending on $A,N$, for which

$$
\operatorname{dist}(Z(0),\mathcal O_A)\leq\delta<\delta_0
\quad\Longrightarrow\quad
\operatorname{dist}(Z(s),\mathcal O_A)\leq C\delta
\quad (|s|\leq c\,\delta^{-N}),\qquad\delta>0.
$$

There is also a statement covering **every** sufficiently small positive amplitude for a specified power. First fix $N$. Then some $A_N>0$ works for all $0<A<A_N$, with the bound's constants allowed to depend on $A,N$. The same conclusions hold for negative amplitudes by internal rotation. In both statements perturbations can change all three conserved quantities. The order and amplitude quantifiers matter. No bound on the growth of constants with $N$ is asserted.

## Integer relations among the half-period phases

Consider the nine positive-sign phase branches of the reduced return used by R-030. Work on a common small interval where the branches in the invariant blocks of R-027 and R-033 are analytic, including their limits at zero. Repeated copies are included. The following expansions use turns over one **half** period with the internal sign compensated. The coefficients $b_j,d_j$ are rational.

| Group | Phase branch |
| --- | --- |
| Two shears $S$ | $1/8+(1555/84816)A^2+O(A^4)$ |
| Three spatial modes $R$ with limiting frequency one | $\sqrt2/8+b_j\sqrt2\, A^2+O(A^4)$ |
| Four higher internal modes $U$ | $\sqrt7/4-1/2+d_j\sqrt7\, A^2+O(A^4)$ |

The five distinct branches are shear, breathing, outer-centroid displacement, and the higher internal modes parallel and perpendicular to the standing polarization. Within the old group $R$, the breathing and centroid coefficients differ. Within $U$, the parallel and perpendicular coefficients also differ. The remaining multiplicities are $2,1,2,2,2$ in this order. [Shear shift, R-027](CP-006-detuning.md) · [Other phase branches, R-033](CP-006-other-phases.md)

Let $n_j$ be arbitrary integers, with one entry for each of the nine coordinates. Call the word group-balanced if its sum within **each of the five distinct branches** vanishes. Write $k_S,k_R,k_U$ for the coarser sums in the table. For any word that fails group balance and any integer $l$, the analytic function

$$
G(A)=\sum_j n_j\sigma_j(A)-l
$$

is not identically zero. If its constant term vanishes, rational independence of $1,\sqrt2,\sqrt7$ gives $k_R=k_U=0$ and $k_S=8m$. Its $A^2$ coefficient is the sum of $8m(1555/84816)$, a rational multiple of $\sqrt2$ and a rational multiple of $\sqrt7$. If it too vanished, independence would give $m=0$. The opposite counts on breathing and centroid modes would then each have to vanish because their coefficients of $\sqrt2$ differ. The same reasoning applies to the parallel and perpendicular counts with $\sqrt7$. This would make the word group-balanced, contrary to hypothesis. Consequently $G$ has no positive zeros sufficiently near zero for each fixed word and integer. If the constant term is nonzero, continuity gives the same conclusion.

Define $E$ as the union of the positive zeros of these functions for all such integer words and $l$. Each set of zeros is discrete in the interval because its function is real analytic and nonidentically zero. The union is countable and hence has measure zero. It is dense after decreasing $A_0$ if necessary. Indeed the shear phase has positive derivative at every sufficiently small $A>0$ by its analytic expansion. The preimages of rational phases are dense there, and each gives a resonance of some pure shear word. Membership in $E$ identifies an exact phase relation. It gives no evidence that the corresponding trajectory is unstable.

## Confinement and how its constants depend on order

Fix a Hamiltonian degree cutoff $D\geq3$. All monomials to this degree form a finite set, and only finitely many target integers can occur in their bounded phase sums. At $A\notin E$, all divisors for monomials which fail group balance are nonzero. For this finite set there is also an interval $(0,A_D)$ without any such zero, by the per-word argument above. At any chosen admissible amplitude the nonzero divisors through degree $D$ stay separated from zero on sufficiently nearby joint energy and momentum levels. This last neighborhood can shrink with $D$.

Use the same section, fixed-point continuation and canonical normalization as in R-030. The five positive spectral clusters are separated for sufficiently small fixed $A>0$ by their limiting phases or their unequal quadratic shifts, and persist on nearby levels. Use block-orthonormal frames. The unitary linear part commutes with independent common-phase rotations in these five blocks. Its homological operator is therefore invertible on the sum of all monomials that fail group balance, even when eigenvalues within one block coincide. Apply the finite normalization through degree $D$ on this subspace. Its remaining Hamiltonian factors preserve each of the five quadratic group actions $J_g=\sum_{j\in g}|z_j|^2/2$ and their positive sum $J$. These actions are expressed in the normalized section coordinates for that degree.

The discarded part of the map is $O(\|z\|^{D})$, so $J$ changes by at most $C_D\|z\|^{D+1}$ on one forward or inverse iterate. As long as $\|z\|$ is bounded by a constant times $\delta$, the same bound holds for the change of each $J_g$. An exit from a ball of radius proportional to $\delta$ requires order $\delta^2$ change in $J$. The first-exit argument gives confinement for $c\,\delta^{-(D-1)}$ iterates. R-030 converts this to physical time and distance, also for perturbations on nearby conserved levels. Taking $D\geq\max(3,N+1)$ proves both statements. [Normal form, remainder and time conversion](CP-006-confinement.md)

Each chosen power uses a finite Taylor expansion. With additional quantitative control on the divisors, R-036 gives a stretched-exponential time bound at almost every small amplitude. All-time nonlinear orbital stability under general perturbations remains open. [Quantitative estimate](CP-006-effective.md)
