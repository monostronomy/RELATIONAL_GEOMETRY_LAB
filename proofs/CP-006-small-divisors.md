# R-035 · A polynomial lower bound on the small divisors

**DERIVED · Q-025.** Let $\sigma(A)\in\mathbb R^5$ list one half-period phase in turns from each of the five distinct branches in R-033. Use the order shear, breathing, outer-centroid displacement, parallel outer field, perpendicular outer field. On a small interval $0<A<A_0$, for Lebesgue-almost every amplitude $A$ and every $\tau>33$, there exists $\gamma(A,\tau)>0$ such that

$$
 |k\cdot\sigma(A)-l|\ \geq\ \gamma(A,\tau)\,\|k\|_\infty^{-\tau}
 \qquad(k\in\mathbb Z^5\setminus\{0\},\quad l\in\mathbb Z).
 \tag{1}
$$

In particular one may use $\tau=34$ throughout this full-measure set. For a monomial in the nine positive modes and their conjugates, $k$ contains the signed totals after collecting copies of each branch. Exact relations between identical copies have $k=0$. For $k\ne0$, minimizing (1) over $l$ gives $|1-e^{2\pi i k\cdot\sigma(A)}|\geq4\gamma(A,\tau)\|k\|_\infty^{-\tau}$, since $2\sin(\pi t)\geq4t$ on $0\leq t\leq1/2$. These are estimates at the standing wave's own energy and angular momenta. [Five phase branches, R-033](CP-006-other-phases.md) · [Finite-order dynamics, R-034](CP-006-arbitrary-order.md)

## An arithmetic lower bound from two Taylor coefficients

The five phases extend analytically through zero. Write $\sigma(A)=v+A^2 w+O(A^4)$. By R-033 the coefficient vectors have the forms

$$
 \begin{aligned}
 v&=(1/8,\sqrt2/8,\sqrt2/8,\sqrt7/4-1/2,\sqrt7/4-1/2),\\
 w&=(a,b_1\sqrt2,b_2\sqrt2,d_1\sqrt7,d_2\sqrt7),
 \end{aligned}
$$

where $a=1555/84816\ne0$, $b_1=91/1488$, $b_2=4643/10416$, $d_1=-48077/296856$, $d_2=-193/5208$. In particular $b_1\ne b_2$ and $d_1\ne d_2$.

Set $G(A)=k\cdot\sigma(A)-l$, $H=\|k\|_\infty\geq1$. Shrink $A_0$ within the common interval of analyticity so the five phases are bounded there. Choose a constant $C_0$ such that $|l|>C_0H$ implies $|G|>1$ throughout the interval. We henceforth consider $|l|\leq C_0H$.

Write $b=G(0)$ and $c=G''(0)/2$. If $b=0$, rational independence of $1,\sqrt2,\sqrt7$ gives $k_2+k_3=k_4+k_5=0$ and $k_1=8l$. In this case

$$
 c=a k_1+(b_1-b_2)k_2\sqrt2+(d_1-d_2)k_4\sqrt7 .
$$

By the same independence, $c=0$ would force $k=0$. Thus at least one of $b,c$ is nonzero. Both lie in the degree-four field $\mathbb Q(\sqrt2,\sqrt7)$. A fixed integer $D>0$ clears their denominators into $\mathbb Z[\sqrt2,\sqrt7]$, and every conjugate of $Db,Dc$ has absolute value bounded by $C H$. For any nonzero one of these algebraic integers the product of its four conjugates is a nonzero integer. Bounding the other three conjugates above gives

$$
 \max(|b|,|c|)\ \geq\ c_0 H^{-3}
 \tag{2}
$$

with $c_0>0$ independent of $k,l$. In particular every $G$ under consideration is a nonzero analytic function.

## Control of small values on an amplitude interval

Let $V$ be the real function space spanned by $1,\sigma_1,\ldots,\sigma_5$ on the connected interval of analyticity containing zero. Its dimension $m$ satisfies $2\leq m\leq6$ since the shear phase varies. Choose a basis $f_1,\ldots,f_m$ and let $\|g\|_V$ be the Euclidean norm of its basis coefficients. The evaluations $g\mapsto g(0)$ and $g\mapsto g''(0)$ are bounded linear functionals, so (2) implies $\|G\|_V\geq c_1 H^{-3}$. The supremum of $|g|$ on any compact interval of positive length gives an equivalent norm by the analytic identity theorem and finite dimensionality.

The Wronskian $W=\det(f_i^{(j)})_{1\leq i\leq m,\,0\leq j<m}$ is analytic and not identically zero. One can see this by eliminating successive leading Taylor coefficients to obtain a basis with distinct orders of vanishing $n_i$ at zero. In its Wronskian the coefficient of degree $\sum n_i-m(m-1)/2$ is the product of the leading coefficients times the Vandermonde determinant of the $n_i$. The derivative factors are the monic falling-factorial polynomials of degrees $0,\ldots,m-1$, which give this same determinant. A change of basis multiplies the Wronskian by a nonzero constant. **SRC-020 · SOURCE.** Bostan and Dumas prove this analytic Wronskian criterion in Theorem 1 and give the Taylor series argument in Lemmas 1-3. [*Wronskians and Linear Independence*](https://arxiv.org/abs/1301.6598)

Fix a closed interval $I$ of positive length in $(0,A_0)$ on which $W$ never vanishes. The inverse Wronskian matrix is bounded there. Consequently, at each point of $I$, each $g$ with $\|g\|_V=1$ has at least one derivative of order $j\in\{0,\ldots,m-1\}$ of magnitude at least $c_I>0$. The derivatives of orders at most $m$ are also bounded above uniformly on this unit sphere and interval. Partition $I$ into finitely many intervals short enough that a derivative of size at least $c_I$ at the midpoint still has magnitude at least $c_I/2$ on that whole piece. The partition works for every $g$ and the derivative chosen on each piece may depend on $g$.

If the derivative has order zero, the set $|g|<t$ on that piece is empty for $t<c_I/2$. For $j\geq1$, let $\mu>0$ be the length of the set where $|g|<t$ on the piece. This set contains $j+1$ points separated pairwise by at least $\mu/(3j)$, since removing neighborhoods of that radius around any $j$ points removes at most $2\mu/3$ in length. The divided difference of order $j$ at those points has absolute value at most $(j+1)t(3j/\mu)^j$ by its explicit interpolation formula. Repeated Rolle's theorem identifies it with $g^{(j)}(\xi)/j!$ at an intermediate point. Hence $\mu\leq C_I t^{1/j}$. Summing the finite partition, using $j\leq5$, and increasing the constant for $c_I/2\leq t\leq1$ gives

$$
 \operatorname{meas}\{A\in I:|g(A)|<t\|g\|_V\}
       \ \leq\ C_I t^{1/5},\qquad 0<t\leq1,\quad 0\ne g\in V .
 \tag{3}
$$

The bound uses only the dimension of the real span. Possible real linear dependencies among the six generating functions are allowed.

## Counting the exceptional amplitudes

First fix $\tau>33$. For $B=2^n$ consider all $k$ with $B\leq H<2B$ and all $|l|\leq C_0 H$. There are $O(B^6)$ such pairs. For each pair the event $|G(A)|<H^{-\tau}$ has measure on $I$ at most $C_I B^{-(\tau-3)/5}$ by (2)-(3). Indeed its threshold after division by $\|G\|_V$ is at most $C B^{-(\tau-3)}$. Thus the measure of the union in this dyadic range is bounded by

$$
 C_I B^{6-(\tau-3)/5}.
$$

The exponent is negative, so the sum of these bounds over $n$ converges. The first Borel-Cantelli lemma implies that almost every $A\in I$ belongs to only finitely many of these events. Also exclude the countable union of the isolated zeros of the nonidentically-zero functions $G$. For each remaining amplitude the finitely many violations have positive $H^\tau|G(A)|$. Taking their minimum together with $1$ gives a positive $\gamma(A,\tau)$ in (1), including all $|l|>C_0H$.

The zeros of $W$ are discrete, and countably many compact intervals as above cover their complement in $(0,A_0)$. Consequently the conclusion for fixed $\tau$ holds almost everywhere on the full amplitude interval. Intersect the full-measure sets for $\tau=33+1/n$, $n=1,2,\ldots$. For any $\tau>33$, one of these exponents is at most $\tau$, proving the simultaneous claim.

R-036 combines these divisor bounds with estimates for the nonlinear coordinate changes, their remainders and the variation of the conserved levels. This gives stretched-exponential confinement for almost every sufficiently small amplitude. [Analytic estimate](CP-006-effective.md)
