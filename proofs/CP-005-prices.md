# Q-008 · A non-Euclidean metric from four tensor parties

**R-014 · DERIVED.** Take four labeled parties over $\mathbb C$. Assign weight zero to party $0$ and weight $1/3$ to each of $1,2,3$. The singleton quantum functional with these weights gives a compatible spectral price for every tensor placed on these four sites. Its binary wires have distances $d(0,i)=1/3$ and $d(i,j)=2/3$ for distinct $i,j\in\{1,2,3\}$. The three latter sites are the leaves of a metric star, and party $0$ is its center. The construction takes party weights as input and computes all six distances.

## The functional and its shared labels

**SRC-010 · SOURCE.** Let $J=\{0,1,2,3\}$ and choose nonnegative weights $\theta_i$ summing to one on the four singleton bipartitions $i\mid J\setminus\{i\}$. Given a nonzero tensor $T$ in a product of finite-dimensional complex spaces, choose inner products. For a tuple $A$ of invertible local maps, let $\psi_A=(\bigotimes_i A_i)T/\|(\bigotimes_i A_i)T\|$ and let $\rho_i(\psi_A)$ be its reduced density matrix at $i$. With $S(\rho)=-\sum_{\lambda>0}\lambda\log_2\lambda$ over the eigenvalues counted with multiplicity, set

$$
H_\theta(T)=\sup_A\sum_{i\in J}\theta_i S(\rho_i(\psi_A)),
\qquad F_\theta(T)=2^{H_\theta(T)}.
$$

Set $H_\theta(0)=-\infty$ and $F_\theta(0)=0$. Christandl, Vrana and Zuiddam prove that $F_\theta$ is a spectral point in this singleton regime. It adds under direct sum over all parties, multiplies under sitewise tensor product and is monotone under restriction. Zero entries in the probability distribution are allowed. [SRC-010, *Universal points in the asymptotic spectrum of tensors*, Definitions 3.15-3.16 and Remark 3.17, p. 23](https://arxiv.org/pdf/1709.07851v3#page=23) · [Theorem 3.30 and Corollary 3.31, p. 27](https://arxiv.org/pdf/1709.07851v3#page=27)

**Proof of R-014.** For a subset $U\subseteq J$ with at least two elements and an integer $q\geq1$, take the shared label $\Delta_U(q)=\sum_{r=1}^q\bigotimes_{i\in U}e_r$. Adjoin a one-dimensional factor at each unused site. With identity maps and orthonormal bases, each occupied marginal is $I_q/q$. Indeed, tracing out another occupied party kills all off-diagonal terms. Every unused marginal is pure. Each local map leaves the marginal rank at an occupied party at most $q$ and the unused marginals pure. The entropy of a state of rank at most $q$ is at most $\log_2 q$, since the uniform distribution maximizes entropy on $q$ outcomes. Thus the identity attains the joint supremum and

$$
H_\theta(\Delta_U(q))=\left(\sum_{i\in U}\theta_i\right)\log_2 q .
$$

A single occupied party has a pure state, so its shared-label price is zero, even if its weight is positive. In particular, for distinct $i,j$, the binary wire has price $\theta_i+\theta_j$. Substitution of the stated weights gives the star distances. The metric on these four sites is the path metric between the four vertices of a tree with three edges of length $1/3$.

## Compatibility on every support

For any placement of the legs of $T$ in $J$, first tensor together the local spaces at each occupied site and then pad by one-dimensional factors at unused sites. Evaluate the resulting tensor with $H_\theta$. This allows arbitrary finite arity and repeated placements. It gives zero for a nonzero scalar or for a nonzero tensor concentrated at one site.

For $U$ of size at least two, put $e_U=\sum_{i\in U}\theta_i$. In this example every such $e_U$ is positive. If $\iota_{U,J}$ pads a tensor by the trivial slots, then

$$
F_U(T)=F_\theta(\iota_{U,J}T)^{1/e_U}
$$

is a spectral point on $U$ by the normalization on subsets in SRC-001. Explicitly, on a nonzero tensor the unused factors have zero entropy and their local invertible maps act by scalars. Dividing the remaining weighted entropy supremum by $e_U$ gives the normalized weights $\theta_i/e_U$ on $U$. For two parties the two marginal entropies coincide by the Schmidt decomposition, so this also gives the usual matrix rank functional: on a rank-$r$ matrix the supremum is $\log_2 r$, attained by making all its nonzero Schmidt coefficients equal. For $U\subseteq V\subseteq J$ of size at least two, padding in two stages equals padding once. Consequently

$$
e_V\log_2 F_V(\iota_{U,V}T)
=H_\theta(\iota_{U,J}T)
=e_U\log_2 F_U(T).
$$

This proves agreement for all tensor prices on overlapping supports, including the zero tensor with its assigned price. The scale $e_U$ is exactly the price of $\Delta_U(2)$. Using it accounts for the different direct sums on a subset and on the full set. [SRC-001, Section 2.2, pp. 7-9, Normalization on subsets](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf#page=8)

## CE-002 · Failure of Hilbert realization

**COUNTEREXAMPLE.** Write $D^{\circ2}=(d(i,j)^2)_{ij}$ and $v=(-3,1,1,1)^\top$. For any points $x_i$ in a real Hilbert space and coefficients with $\sum_i v_i=0$, expansion gives $\sum_{ij}v_i v_j\|x_i-x_j\|^2=-2\|\sum_i v_i x_i\|^2\leq0$. For the star, however, the six ordered center-leaf terms contribute $-2$ and the six ordered leaf-leaf terms contribute $8/3$. Therefore $v^\top D^{\circ2}v=2/3$ and $v^\top Gv=-1/3$ for the centered Gram matrix of DEF-003. Equivalently, in a Hilbert realization every pair of leaves would have to be antipodal around the center. Three distinct leaves cannot satisfy that condition.

**Scope of FAIL-003.** The choice of a spectral functional can determine a finite geometry before any coordinates are specified. The spectral axioms and support compatibility allow a geometry that fails the Euclidean test required by M-002. The weight assignment already distinguishes the center from the leaves. A rule selecting the functional and explaining the Euclidean input to M-002 remains open. SRC-001's mean-width formula assumes an isometrically embedded Euclidean flat. The construction above only requires placements on the four named sites. It makes no assumption about extra points on the tree edges or a physical interpretation of the prices. [Founding definitions and FAIL-003](../relational_geometry_research_ledger.md) · [SRC-001, Theorem 5.3, p. 25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf#page=25)
