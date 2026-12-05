# R-022 · Every distinct-data descent converges to one configuration

**DERIVED · Q-014.** Fix $0\leq t\leq1$ in M-002 and start from four pairwise distinct planar sites. The solution has finite total path length in the product Euclidean metric. Each labeled site converges, its velocity tends to zero, and the limiting configuration is a classical stationary point of $E_t$. This includes orientation and applies when a continuum of stationary points is present. For $t>0$ all limiting sites are distinct. For $t=0$ the only possible limit with a coincidence, in centered coordinates and up to labels, is

$$
(-\alpha u,\ 0,\ 0,\ \alpha u),\qquad
\alpha=2/\sqrt3,\quad |u|=1 .
$$

This limit occurs from distinct collinear starts. Initial coincidences belong to the separate evolution problem of CE-003. [Objective and metric](../models/M-002.md) · [Global flow and separation](CP-005-flow.md)

## Finite length

Use the six-dimensional centered space, which is isometric to $\mathbb R^6$. The centroid stays fixed. Put $f=E_t=\|x\|^2/2-F_t$. R-015 gives a bounded, globally defined $C^1$ trajectory of pairwise distinct sites, with $\dot x=-\nabla f(x)$ and $(f\circ x)'=-\|\dot x\|^2$. Continuity and boundedness on the compact trajectory closure give a finite limiting energy $E_\infty$. In particular

$$
f(x(s))-E_\infty=\int_s^\infty\|\dot x(v)\|^2\,dv .
$$

In fact the speed tends to zero pointwise. For $h>0$ write $d(s)=x(s+h)-x(s)$. Convexity of $F_t$ gives $(\nabla F_t(x(s+h))-\nabla F_t(x(s)))\cdot d(s)\geq0$. The equation of motion implies $(\|d\|^2)'\geq-2\|d\|^2$. Thus $e^s\|d(s)\|/h$ is nondecreasing in $s$. Taking $h\downarrow0$ shows that $e^s\|\dot x(s)\|$ is nondecreasing as well. Integrating the resulting lower bound on the future speed yields

$$
\tfrac12\|\dot x(s)\|^2\leq f(x(s))-E_\infty .
$$

Choose a cluster point $P$, so $f(P)=E_\infty$. Along a sequence $x(s_n)\to P$, the ordinary gradients $\nabla f(x(s_n))$ tend to zero. Hence $P$ is a limiting-subgradient critical point, including if a pair coincides there. Here a Fréchet subgradient is a vector $v$ satisfying $f(z)\geq f(x)+v\cdot(z-x)+o(\|z-x\|)$ as $z\to x$. The limiting subdifferential $\partial f(x)$ consists of limits of such vectors at $x_n\to x$ with $f(x_n)\to f(x)$. At every finite-time point $f$ is $C^1$ in a neighborhood by R-015, so this subdifferential contains just its ordinary gradient.

**SRC-014 · SOURCE.** The nonsmooth Łojasiewicz gradient inequality of Bolte, Daniilidis and Lewis, Theorem 3.1, applies to a continuous subanalytic function on its closed domain near a limiting-subgradient critical point. Here $f$ is continuous on the entire centered space and is semialgebraic, hence subanalytic. Indeed, each pair length is a nonnegative square root of a polynomial. There are finitely many choices of the hull vertices and their cyclic order. Orientation determinants and segment membership distinguish these cases by polynomial equalities and inequalities. On each polygon case $W$ is half a sum of edge lengths. On the collinear cases it is the largest pair distance, including zero at complete collapse. These formulas give a finite semialgebraic graph for $f$. [Theorem 3.1, p. 1213, and Definitions 2.10–2.11](https://people.orie.cornell.edu/aslewis/publications/07-lojasiewicz.pdf#page=9)

Consequently there are $R,c>0$ and $0\leq\theta<1$ such that at every distinct state $z$ in $B(P,R)$ with $f(z)>E_\infty$,

$$
\|\nabla f(z)\|\geq c(f(z)-E_\infty)^\theta .
$$

If the energy reaches $E_\infty$ at a finite time, the dissipation identity makes the subsequent path constant. Otherwise set $g(s)=f(x(s))-E_\infty>0$. While the trajectory is in this ball,

$$
-\frac{d}{ds}g^{1-\theta}
=(1-\theta)g^{-\theta}\|\dot x\|^2
\geq c(1-\theta)\|\dot x\| .
$$

Choose $s_n$ so late that $\|x(s_n)-P\|<R/3$ and $g(s_n)^{1-\theta}/[c(1-\theta)]<R/3$. A first subsequent exit from the ball would require length at least $2R/3$, whereas integration up to that exit bounds its length by $R/3$. The entire tail stays in the ball and has finite length by the same estimate. The preceding compact time interval also has finite length. Thus the path is Cauchy at infinity and converges to $P$ itself.

## The limiting configuration

When the limiting sites are distinct, continuity of the gradient and the speed estimate give $\nabla f(P)=0$. This covers every $t>0$ by the pair separation in R-015. It remains to examine a limiting collision at $t=0$, when $F_0=\alpha W$.

For each finite $s$, let $A_i(s)$ be the angles $\varphi\in[0,2\pi)$ where $x_i(s)$ is the unique maximizer of $n_\varphi\cdot x_j(s)$, with $n_\varphi=(\cos\varphi,\sin\varphi)$. Except for finitely many ties the maximizer is unique. Combining the minimum in the half-circle formula of R-015 with the maximum in the opposite direction gives the width gradient block

$$
g_i(s)=\nabla_iW(x(s))=\tfrac12\int_{A_i(s)} n_\varphi\,d\varphi .
$$

By the equation of motion and vanishing velocity, $\alpha g_i(s)\to P_i$. Suppose $P_i=P_j$ and write $u_s=(x_i(s)-x_j(s))/d_{ij}(s)$. Then $g_i\cdot u_s\geq0$ and $g_j\cdot u_s\leq0$, by the signs of the integrands on their respective sets of maximizing angles. Since $g_i-g_j\to0$, both scalar products tend to zero. For $0<\epsilon<1$, the set of all angles with $0\leq n_\varphi\cdot u_s\leq\epsilon$ has length $2\arcsin\epsilon$. On the remaining part of $A_i(s)$ the integrand projected along $u_s$ is at least $\epsilon$, giving

$$
|A_i(s)|\leq 2\arcsin\epsilon+2(g_i(s)\cdot u_s)/\epsilon .
$$

Letting first $s\to\infty$ and then $\epsilon\downarrow0$ shows $|A_i(s)|\to0$, hence $g_i(s)\to0$. The same proof with $-u_s$ applies to $j$. Every pair that coincides in the limit must therefore be at the centroid.

Complete collapse is impossible. The width is at least the diameter, since each of the two boundary chains between diameter endpoints has length at least their distance, with equality for a segment. Also $4\|x\|^2=\sum_{i<j}d_{ij}^2\leq6\operatorname{diam}(x)^2$. At finite times homogeneity gives $x\cdot\nabla W(x)=W(x)$, whence $\|\nabla W(x)\|\geq\sqrt{2/3}$. Complete collapse and vanishing speed would give $\alpha\nabla W(x(s))=x(s)+\dot x(s)\to0$, a contradiction.

There are thus exactly two coincident labels at zero. Centering puts the remaining sites at $\pm r u$ for $r>0$ and $|u|=1$. In every direction except the perpendicular to this line the unique maximum and minimum are its endpoints. The dominated-convergence argument for the width derivative in R-015 applies even with the middle labels tied, because the extrema are unique at almost every angle. It also gives convergence of the finite-time width gradients to the gradient at $P$ by integrating the maximizing labels. Integrating $n_\varphi/2$ on the semicircle exposing each endpoint gives the two endpoint gradients $\pm u$ and the middle gradients zero. Hence $r=\alpha$ and $\nabla E_0(P)=0$ in the ordinary sense.

Conversely take the centered distinct collinear start $(-Lu,-qu,qu,Lu)$ with $0<q<L$. R-015 preserves collinearity and order. The inner sites decay as $\pm q e^{-s}u$, and the two endpoints follow $\pm[\alpha+(L-\alpha)e^{-s}]u$. This realizes the stated limit. It has energy $-\alpha^2=-4/3$. The finite-length result identifies convergence to a single configuration even when several stationary shapes or a whole rotation orbit have the same energy. Which stationary configuration is reached from a general initial condition remains open.
