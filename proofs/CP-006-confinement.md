# R-030 · Long-time confinement under general perturbations

**DERIVED · Q-020, partial answer to Q-018.** Fix a sufficiently small nonzero standing-wave amplitude $A$ of R-024. Let $\mathcal O_A$ consist of all time phases of this solution and their independent spatial and internal rotations, including velocities. Use Euclidean distance in the full centered phase space. There are constants $c_A,C_A,\delta_A>0$ such that

$$
\operatorname{dist}(Z(0),\mathcal O_A)\leq \delta<\delta_A
\quad\Longrightarrow\quad
\operatorname{dist}(Z(s),\mathcal O_A)\leq C_A\delta
\quad\text{for } |s|\leq c_A\delta^{-8},\qquad \delta>0 .
$$

Perturbations may distort the triangle, excite other field modes and change the energy or either angular momentum. The bound applies separately at each fixed amplitude. It gives a finite confinement time, which increases as the perturbation shrinks. [Wave](CP-005-standing.md) · [Linear spectrum](CP-005-floquet.md) · [Shear detuning](CP-006-detuning.md)

## A return after half a field cycle

Write $m=(\mathcal H,j_x,j_u)$ for energy and spatial and internal angular momentum. The centered phase space has dimension 24, and the Hamiltonian is analytic near the compact standing orbit in the triangle chamber. At its turning point the three differentials $dm$ are independent by R-025. The three commuting Hamiltonian vector fields generate time evolution and the two rotations. The restriction of the symplectic form to a joint level of $m$ has precisely these three vectors as its kernel. Indeed, the symplectic orthogonal of the common kernel of the three covectors is the span of their Hamiltonian vectors, which lie in that kernel since the integrals commute.

Take the local section $\langle u,\dot u\rangle=0$ near the reference turning point. At that point $\|u\|=|A|$, and the time derivative of the section function is $-4(1+r(0)^2)A^2\ne0$. Fix the two orientations locally, for example by aligning the first spatial site and the collective field vector $\sum_i e_i u_i$ with their reference axes. The rotations act freely there, and these two gauges are transverse to their generators. On each nearby joint level the resulting slice has dimension 18 and a nondegenerate restricted symplectic form. At time $P(A)/2$, with $P(A)$ the full field period, the standing state comes back to this slice after an internal rotation through $\pi$. The crossing with zero field a quarter period earlier lies outside the section neighborhood. Smooth dependence and transversality give a local return $F_m$ for this half cycle by following the flow to the crossing and restoring the two gauges. The extra components in the derivative from varying the elapsed time or gauge angles lie in the kernel just identified. Thus $F_m$ is symplectic on its slice. This construction uses full Cartesian evolution between crossings, including at zero field.

For clarity about the limiting spectrum, first take the full linearized half-period flow followed by the internal rotation through $\pi$. At the standing orbit its square is the full monodromy, by rotational equivariance. At zero amplitude one can take the limit of this full matrix even though the turning section degenerates. The positive-frequency eigendirections transverse to the orbit have the following half-return phases, measured in turns modulo one.

| Group | Multiplicity | Limiting phase |
| --- | ---: | --- |
| Spatial shears | 2 | $\sigma_S=1/8$ |
| Remaining positive-frequency spatial modes | 3 | $\sigma_R=\sqrt2/8$ |
| Higher internal modes | 4 | $\sigma_U=\sqrt7/4-1/2$ |

In fact the spatial frequencies $1/\sqrt2,1$ evolve for time $\pi/\sqrt8$. Internal frequency $\sqrt{14}$ evolves for that same time and its vector is then multiplied by $-1$. The negative-frequency directions give the conjugate phases. All the listed phases are in $(0,1/2)$ and distinct between groups. Only after fixing $A\ne0$ do we pass to the regular section. Each of the 18 nonreal modes lies in the tangent to the three levels because the integral differentials are invariant. Its image modulo the three generators survives. Dimension gives all 18 eigenvalues of the return derivative. The shear phase is exactly $\mu(A)/2$ by the squaring identity, the limiting branch $1/8$ and R-026.

No transverse multiplier is one. The implicit function theorem therefore continues the reduced fixed point smoothly to nearby values of $m$. Denote the derivative at it by $M_m$. The nonreal groups have definite Krein sign: for the limiting oscillator with frequency $\nu>0$ the positive-frequency vector $(q,i\nu q)$ has positive Hermitian norm for the form $-i\bar z^\top\mathbb J z$ of R-025. The internal sign rotation changes its phase, with the eigenspace unchanged. Positivity on each cluster persists by continuity of its spectral projection, first for the full glued matrix at small $A$, then for the symplectic slice and nearby $m$ at fixed $A$. On the quotient the form agrees with that on the full nonreal modes because the removed directions are in the kernel on a joint level.

These facts give real symplectic linear coordinates in which $M_m$ is unitary on nine complex coordinates. To see this, take the sum of the positive-sign clusters and its complex conjugate. The complex bilinear symplectic form vanishes on the positive sum, since products of two multipliers there stay away from one and the form is invariant. The definite Hermitian form on it supplies an orthonormal basis. Its real and imaginary parts, with the common symplectic normalization, give the coordinates. The positive subspace and a frame in it can be chosen smoothly by spectral projection and orthonormalization even if repeated eigenvalues split. The nonlinear slice coordinates can likewise be taken canonical with smooth dependence on $m$. Locally this follows by identifying the slice tangents, taking a radial primitive of the difference of its closed symplectic form from the constant one, and applying the local change of variables along their linear interpolation (the Darboux argument). Work throughout on a sufficiently small neighborhood of the reference level.

## Which terms can change the total oscillator action?

Use complex canonical coordinates $z$ in which $J(z)=\sum_{j=1}^{9}|z_j|^2/2$ generates simultaneous phase rotation, up to the choice of sign and common normalization. Call a monomial $z^p\bar z^q$ balanced when $|p|=|q|$. Its Hamiltonian flow preserves $J$, since its bracket with $J$ vanishes. To remove a term of Hamiltonian degree $d=|p|+|q|$, the linear equation for a symplectic map has divisor $1-\exp(2\pi i\sum_j(p_j-q_j)\sigma_j)$. An overall phase-sign convention conjugates this divisor and leaves its zeros unchanged.

There is no zero divisor for an unbalanced monomial with $3\leq d\leq9$ at any sufficiently small nonzero $A$. At zero amplitude a resonance requires

$$
\frac{k_S}{8}+\frac{k_R\sqrt2}{8}
       +k_U\left(\frac{\sqrt7}{4}-\frac12\right)\in\mathbb Z,
$$

where each $k$ is the net number of factors of that group. The rational linear independence of $1,\sqrt2,\sqrt7$ forces $k_R=k_U=0$ and $k_S\in8\mathbb Z$. For instance in the biquadratic field one may independently reverse the signs of $\sqrt2$ and $\sqrt7$. Up to degree seven only balanced terms can satisfy this condition. In degree eight the only unbalanced candidates contain eight shears of the same sign. Their half-return phase sum is $\pm4\mu(A)$. R-027 gives $4\mu(A)=1+4(1555/42408)A^2+O(A^4)$, strictly between 1 and 2 for sufficiently small nonzero $A$. In degree nine, $d-(k_S+k_R+k_U)$ is even, which excludes the limiting congruence. There are finitely many words, so every other unbalanced divisor that was nonzero at zero amplitude stays nonzero. Upon fixing $A$, the same nonvanishing holds on a sufficiently small neighborhood of $m$. The lower bound on the degree-eight divisor can deteriorate as $A\to0$.

## Finite normal form and the time estimate

Here is the local normalization argument. In coordinates centered at the continued fixed point, represent the return jet as its linear part followed by successive time-one maps of homogeneous Hamiltonians of degrees $3,\ldots,9$. To obtain the next factor after removing the previous ones, the first unmatched homogeneous vector term of the residual symplectic map is an infinitesimal symplectic vector field. Contraction with the constant symplectic form is a closed polynomial one-form and has a homogeneous primitive one degree higher by radial integration. The time-one flow of this Hamiltonian matches the unmatched term. This proves the factorization degree by degree, with a map remainder $O(\|z\|^9)$ after degree nine.

Conjugating at degree $d$ by another homogeneous Hamiltonian flow adds the difference between its generator and its pullback by $M_m$, up to a choice of sign. Commutators with the earlier nonlinear factors have higher degree. The pullback preserves total phase weight since $M_m$ is unitary. Diagonalizing this unitary operator at a single parameter gives the divisors displayed above, so the difference operator is invertible on the entire unbalanced subspace. In fixed smooth frames its inverse stays bounded for $m$ near the chosen level. Remove just these terms, using conjugate coefficients in pairs for real transformations. Induction leaves only balanced generators through degree nine. Their time-one flows and $M_m$ all preserve $J$. All operations use finitely many jets and smooth local changes, so the stated Taylor remainder is uniform near each fixed reference level. This argument allows exact resonances within the balanced terms. **SRC-019 · SOURCE.** Related normalization of symplectic maps by Lie transforms is developed by Sansottera, Giorgilli and Carletti. [*High-order control for symplectic maps*](https://arxiv.org/abs/1510.06561)

In the normalized coordinates the resulting map $F$ and its inverse satisfy

$$
|J(F^{\pm1}z)-J(z)|\leq C\|z\|^{10}.
$$

Indeed the error in the map is of order nine, and the derivative of $J$ is of order one in $\|z\|$. The inverse has the same order of agreement with the inverse of the $J$-preserving part. If $\|z_0\|\leq d$, a first exit from radius $2d$ requires a change of $J$ of order $d^2$, whereas $n$ iterates before and including that exit change $J$ by at most $Cn(2d)^{10}$. Taking $|n|\leq c d^{-8}$ for a small enough fixed $c$ prevents the exit. The constants can be chosen uniformly on the chosen neighborhood of $m$.

Finally a perturbation of size $\delta$ has integrals differing by $O_A(\delta)$, and its continued reduced fixed point differs from the reference one by $O_A(\delta)$. The passage to a section and the coordinate changes are locally Lipschitz. Compactness of $\mathcal O_A$ and transversality give a bound $d\leq C'_A\delta$ after reaching a section in bounded time. Between successive sections the return times are bounded above and bounded away from zero. Smooth dependence for these bounded intervals carries the section estimate back to phase space modulo time and the two rotations. Trajectories trapped in this tube stay in the smooth triangle chamber. This proves the claimed bound in both time directions. Control for all time under unrestricted perturbations remains open.
