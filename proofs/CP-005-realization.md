# When wire prices fit a Euclidean space

R-014 gives a family in which the binary wire between distinct parties $i,j$ costs $r_i+r_j$. Here $r_i$ is the weight on party $i$ in a singleton quantum functional over $\mathbb C$. The weights are nonnegative and sum to one. For $n\geq3$ use the singleton cuts of those $n$ parties as in R-014, combining coincident bipartitions if needed for $n=2$. The entropy argument for a shared label carries over unchanged. For the distance calculations alone the weights may be arbitrarily scaled. The diagonal distance is always zero. [Functional and normalization](CP-005-prices.md)

## R-018 · A complete Euclidean test for these weights

**DERIVED · Q-010.** Suppose $n\geq2$ and every $r_i>0$. Put $\kappa_i=1/r_i$. The wire distances admit a realization in a real Euclidean space exactly when

$$
\left(\sum_i\kappa_i\right)^2\ \geq\ (n-2)\sum_i\kappa_i^2. \tag{1}
$$

Strict inequality gives minimal affine dimension $n-1$. Equality gives dimension $n-2$. Failure gives one negative centered Gram eigenvalue.

**Proof.** Let $D=(d_{ij})$ be the wire table, $D^{\circ2}$ its entrywise square, and $c$ any real vector with $\sum c_i=0$. Include all diagonal terms of $(r_i+r_j)^2$ and then subtract their contributions $4r_i^2c_i^2$. The $r_i^2+r_j^2$ terms in the full sum vanish, giving

$$
-\tfrac12 c^\top D^{\circ2}c=2\sum_i r_i^2c_i^2-\left(\sum_i r_i c_i\right)^2.
$$

The bijection $y_i=r_i c_i$ maps the centered subspace onto $\kappa^\perp$. On this hyperplane the form is $2\|y\|^2-\langle P\mathbf1,y\rangle^2$ with $P$ the orthogonal projection onto $\kappa^\perp$. Its only possible loss of positivity is along $P\mathbf1$, whose squared length is $n-(\sum\kappa_i)^2/\sum\kappa_i^2$. If that vector is zero, the form is positive definite. Otherwise the coefficient along it is $2-\|P\mathbf1\|^2$ and all other directions have coefficient $2$. This proves the inequality and ranks by the centered Gram criterion of R-001. In the failing case, $y=P\mathbf1$ supplies an explicit witness. [R-001 and DEF-003](../relational_geometry_research_ledger.md)

If at least one weight is zero, all zero-weight labels have distance zero to each other and may be identified for the Euclidean test. With a zero-weight label as origin the $m$ positive labels have lengths $r_i$, and the law of cosines gives inner products $-r_i r_j$ for distinct $i,j$. Their Gram matrix is $\operatorname{diag}(r)(2I_m-\mathbf1\mathbf1^\top)\operatorname{diag}(r)$. Its sign on $\mathbf1$ before congruence is governed by $2-m$ and it is positive on the orthogonal complement. For $m=1,2$ the realization lies on a line. For $m\geq3$ there is one negative direction. The all-zero distance table has affine dimension zero and is excluded by probability normalization. Multiple zero sites describe a pseudometric on labels.

**SRC-013 · SOURCE.** Any positive-weight realization can be viewed as centers of mutually externally tangent balls of radii $r_i$. At dimension $n-2$, equality in (1) is the classical Descartes-Soddy-Gossett curvature relation. The distance-matrix calculation also distinguishes the strict and impossible cases. [Lagarias, Mallows and Wilks, *Beyond the Descartes circle theorem*](https://arxiv.org/abs/math/0101066)

## R-020 · Matching every triple can still give the wrong four-site price

**DERIVED · Q-011.** Take four positive singleton weights whose wire distances fit in the plane. Geometric width agrees with their binary shared-label price on every proper nonempty subset. On the four-site set the price exceeds its geometric width by exactly the weight of the unique interior site.

**Proof.** Every triple has strict triangle inequalities since $d_{ij}+d_{jk}-d_{ik}=2r_j>0$. If the four sites were the vertices of a convex quadrilateral, its diagonals would cross. Applying the strict triangle inequality to the broken paths through their intersection shows that the sum of the diagonals exceeds the sum of either pair of opposite sides. Here every matching has the same sum $\sum_i r_i$. Thus exactly one site $j$ lies strictly inside the triangle of the others. For a singleton both quantities vanish. For a pair the segment length equals the wire price. For a triple the half-perimeter is the sum of its three weights, precisely the binary shared-label price from R-014. On all four sites the hull still has width $\sum_{i\ne j}r_i$, while the four-party shared label costs $\sum_i r_i$. For a label with $q\geq2$ values the price discrepancy from $W\log_2 q$ is $r_j\log_2 q$.

The interior label is identifiable from the weights. In the four-site planar case (1) is an equality. With $K=\sum\kappa_i$ it gives $\sum\kappa_i^2=K^2/2$. Exactly one $\kappa_j>K/2$, since otherwise summing $\kappa_i^2\leq(K/2)\kappa_i$ would give strict inequality for these four positive entries. The kernel vector in the centered Gram calculation is $c_i=\kappa_i(1-2\kappa_i/K)$. Its entries sum to zero and $\sum c_i x_i=0$, by the squared-distance identity. Only $c_j$ is negative, so $x_j$ is a strict convex combination of the others. The four-site discrepancy is therefore the smallest of the four weights.

For an explicit case choose three equal leaf weights $b$ and one weight $a=(2/\sqrt3-1)b$, normalized by $a+3b=1$. The leaf triangle has side $2b$ and circumradius $2b/\sqrt3=a+b$. Put the fourth site at its center. With $b=1/(2+2/\sqrt3)$ the four-site price is $1$ and its width is $3b$. In the general family $(a,b,b,b)$ with $b>0$, any fourth point equidistant from the three leaves projects orthogonally to their circumcenter. Its squared height is $(a+b)^2-4b^2/3$. A positive value gives a three-dimensional realization, zero gives the displayed planar realization and a negative value rules out every Hilbert realization.

The same finite wire table thus supports two different four-site prices. One is the singleton functional above. For the other, place the realized sites in one of the Euclidean spectral flats whose existence is stated in SRC-001, Theorem 1.2, and restrict that system to these sites. Theorem 5.3 gives the width price there. Both constructions agree on wire prices and on the common labels of every triple. Consequently even Euclidean pair data and agreement of all triple common-label prices do not by themselves establish the flat extension assumed by M-002. This example uses specified party weights. The dynamical selection of a Euclidean input from information is still open. [SRC-001, Theorems 1.2 and 5.3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)
