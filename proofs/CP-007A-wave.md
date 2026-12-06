# A specified standing wave and its response to a disturbance

At field amplitude $A=1/50$, every centered disturbance of size $\delta\le10^{-6}$ stays within $100\delta$ of the undisturbed wave for eight model time units in either direction, starting at any phase. This covers more than three full wave periods in each direction. A larger disturbance, up to $10^{-3}$, keeps label four strictly inside for all time, with each outer side within $0.106$ of $\sqrt3$. Both results allow arbitrary changes of shape, polarization, energy and angular momenta. Distance is the ordinary Euclidean norm on all centered positions, internal fields and their velocities. [M-003](../models/M-003.md) · [Sharp hull threshold](CP-007A-hull.md)

## R-041B · An explicit shooting bracket

**DERIVED · Q-016, Q-031.** Write $X_i$ for the three radius-one reference triangle vertices, $X_4=0$, $e=(1,1,1,-3)/\sqrt{12}$, and fix a unit internal vector $\xi$. In the invariant family $x_i=rX_i$, $u_i=Ae_i h\xi$, put $c=4A^2/3$. For every $0<c<1$ there is a periodic solution with $h(0)=1$, $1-c<r(0)<1$ and zero velocities at this turning point. Its first field zero $T$, giving full period $4T$, satisfies
$$
 \frac{\pi}{2\sqrt8}\le T\le\frac{\pi}{4\sqrt{1+(1-c)^2}}.
 \tag{1}
$$
Throughout the period, $1-c\le r\le1$ and $|h|\le1$. For $0<c\le1/1000$ the turning radius is unique in this bracket, and the solution continues the branch of R-024 from zero amplitude. [Local branch and symmetries](CP-005-standing.md)

**Proof.** Shoot from $r(0)=p\in[1-c,1]$. The equations are $r''+r=1-crh^2$ and $h''+4(1+r^2)h=0$, with derivatives in model time. While $r,h$ are positive up to time $\pi/4$, $h$ decreases from one. Variation of constants gives
$$
 r(s)=1+(p-1)\cos s-c\int_0^s\sin(s-v)r(v)h(v)^2\,dv .
$$
It follows first that $r\le1$, then that $r\ge1+(p-1)\cos s-c(1-\cos s)\ge1-c$. This excludes a first zero of $r$. The equations also bound the velocities on this interval. The field has a first zero by $\pi/4$ since its squared frequency is at least 4. More precisely comparison with cosines of frequencies $2\sqrt{1+(1-c)^2}$ and $\sqrt8$ gives (1). For the comparison, if $y=\cos(ks)$ the derivative of $h'y-hy'$ is $(k^2-4(1+r^2))hy$. Integrate its sign up to the earlier first zero. Also $h'(T)<0$ by strict concavity up to the zero. This transverse first zero depends continuously and locally analytically on the parameters by ODE dependence and the implicit function theorem.

At $T$ the shooting function is
$$
 F(p,c)=r'(T)=(1-p)\sin T-c\int_0^T\cos(T-v)r(v)h(v)^2\,dv .
$$
The integral is positive and strictly less than $\sin T$. The signs at $p=1-c$ and $p=1$ are respectively positive and negative. At an intervening root, reflection about $T$ makes $r$ even and $h$ odd since $r'(T)=h(T)=0$. Uniqueness, the initial rest condition and the symmetry $h\mapsto-h$ extend the orbit with $r(s+2T)=r(s)$ and $h(s+2T)=-h(s)$. On the first quarter $h$ decreases strictly from one to zero, so four quarters give its fundamental period.

For uniqueness when $c\le1/1000$, differentiate at fixed time in $p$ and set $U=\partial_p r$, $V=\partial_p h$. Initially $U=1$ and $V=U'=V'=0$. They satisfy
$$
 U''+U=-c(h^2U+2rhV),\qquad V''+8V=4(1-r^2)V-8rhU.
$$
Let $a,b$ be the suprema of $|U|,|V|$ up to $T<1$. The sine kernels obey $|\sin(\omega s)|/\omega\le s$ and $1-r^2\le2c$. Consequently $a\le1+c(a+2b)/2$ and $b\le4cb+4a$, implying $a<2$, $b<10$. Concavity gives $-h'(T)\ge1/T>1$, so $|T_p|=|V(T)/h'(T)|<10$. Differentiating the first variation-of-constants formula for $U$ in time gives $U'(T)\le-\sin T+22c$. Since $r''(T)=1-r(T)\in[0,c]$, one has
$$
 F_p=U'(T)+r''(T)T_p\le-\sin(1/2)+32c<0.
$$
Here (1) gives $1/2<T<1$. Each root is simple and depends analytically on $c$. As $c\to0$ its bracket shrinks to $p=1$ and (1) shrinks to $T=\pi/(2\sqrt8)$. The local uniqueness theorem of R-024 identifies the branch near zero, and uniqueness throughout this interval continues it to $A=1/50$, where $c=1/1875$. Larger $c<1$ in the existence statement need no uniqueness assumption.

At the turning point the energy formula in R-017 gives
$$
 \mathcal H+3/2-4A^2=(1-p)\bigl(\tfrac32(1-p)-2A^2(1+p)\bigr)<0.
 \tag{2}
$$
Indeed $\tfrac32(1-p)<\tfrac32 c=2A^2$ and $p>0$. In particular the specified orbit has excess energy below $1/625$, compared with $7/90$ at first possible edge contact. The construction uses the two time-reversal symmetries of this Hamiltonian. [R-017](../models/M-003.md#r-017--a-field-that-moves-the-sites-in-time) · [SRC-015, Devaney, Sections I and VIII](https://doi.org/10.1090/S0002-9947-1976-0402815-3)

## R-041C · Tracking a full disturbance for eight time units

**DERIVED · Q-031.** Fix $A=1/50$. Compare solutions at the same times with the reference orientation, polarization and starting phase fixed. Write $q=(x,u)$, $w=\dot q$, and let $d,v$ be the differences in $q,w$. Until the ordinary phase-space error reaches $10^{-4}$, each point of the straight segment between the two configurations lies inside the same triangle chamber. In fact in each unit spatial direction the reference outer triangle has support at least $r/2$. Moving each vertex by at most $10^{-4}$ keeps the disk of radius $r/2-10^{-4}$ about zero in the triangle, while the fourth site has norm at most $10^{-4}$.

Write $K_x^*=D^2V(X)$, and $L^*=L(X)$ on centered fields. The eigenvalues of $K_x^*$ are $0,1/2,1/2,1,1,1$ and those of $L^*$ are 8 and 14. Define $B=\operatorname{diag}(K_x^*+\tfrac14\mathrm{Id},L^*)$. The quadratic norm $N^2=|v|^2+\langle d,Bd\rangle$ satisfies
$$
 \tfrac12\|(d,v)\|\le N\le\sqrt{14}\|(d,v)\|.
 \tag{3}
$$
The added quarter controls spatial rotation. The exact difference equation is $\dot d=v,\ \dot v=-Kd$, where $K$ is the integral of the full potential Hessian along the configuration segment. Thus $(N^2)'=2\langle v,(B-K)d\rangle$. [Spatial Hessian](CP-002.md#r-006--local-attraction-and-its-scope) · [Internal eigenvalues](../models/M-003.md#r-019--orbital-stability-at-small-nonzero-amplitude)

Here are bounds on that full Hessian at every point of the segment. For an edge write $x_e=x_i-x_j$, with analogous notation for $X_e,u_e$, and use operator norms induced by the product Euclidean norms. The complete graph incidence operator taking sites to edge differences has norm 2, by $\sum_E|z_i-z_j|^2=4\sum_i|z_i-\bar z|^2$. The triangle incidence operator has norm $\sqrt3$ by the same identity. Along the segment every edge differs from $X_e$ by at most $\sqrt3 c+\sqrt2\,10^{-4}<0.0011$. Every outer length exceeds $1.73$, including on the segment back to $X$, and every length is less than $1.734$. Along a spoke, $|x_e|<1.001$ and $|u_e|\le2A/\sqrt3+\sqrt2\,10^{-4}$. Along an outer edge $|u_e|\le\sqrt2\,10^{-4}$. Thus $\max |u_e|<0.0234$ and $\max |x_e||u_e|<0.0234$.

- **Spatial block.** On the outer edges $D^2|z|=(\mathrm{Id}-\hat z\hat z^\top)/|z|$ has derivative bounded by $3/|z|^2$ in unit directions, by the product rule. The variation of the perimeter Hessian in $V$ is at most $(3/\sqrt3)\,3(0.0011)/1.73^2$ after applying the triangle incidence operator. The field adds a spatial Hessian of norm at most $4(0.0234)^2$. Together $\|K_{xx}-K_x^*\|<0.0042$.
- **Mixed block.** The mixed edge derivative is $2x_eu_e^\top$. Applying the full incidence operators gives $\|K_{xu}\|=\|K_{ux}\|\le8\max |x_e||u_e|<0.188$.
- **Internal block.** The change in edge weight is bounded by $(1.734+\sqrt3)0.0011$. Thus $\|K_{uu}-L^*\|<0.016$.

The estimates survive integration. Multiply the block differences by $B^{-1/2}$ on the right, using its block norms $2$ and $1/\sqrt8$. The resulting operator norm is at most the norm of the two-by-two matrix of block bounds, in turn at most its Frobenius norm. In particular
$$
 \|(B-K)B^{-1/2}\|
 \le \sqrt{0.509^2+0.067^2+0.376^2+0.006^2}<0.64.
$$
By $2|v|\,|B^{1/2}d|\le N^2$, this gives $|(N^2)'|\le0.64N^2$. Integration in either direction and (3) show that for $|s|\le8$ the error is bounded by $2\sqrt{14}\exp(0.32|s|)\delta<97\delta$. This strict improvement over $100\delta$ excludes a first exit when $\delta\le10^{-6}$. For $\delta=0$ use uniqueness. Boundedness inside the smooth chamber gives continuation for the whole interval. By (1) three periods take less than $6.7$ time units. This finite-time estimate uses the full nonlinear equation and makes no arithmetic assumption on the five return phases. The method of bounding growth by the symmetric part of a linearized difference equation is classical. [Soderlind, *The logarithmic norm: History and modern theory*](https://doi.org/10.1007/s10543-006-0069-9)

## The geometry of a larger disturbance for all time

**DERIVED · Corollary of R-041A and R-041B.** Start at any phase with $\delta\le10^{-3}$. In the triangle chamber write $2(\mathcal H+3/2)=\|\Phi\|^2$, using (1) of R-041A. The entries of $\Phi$ are the velocities, the three outer residuals $(d_{ij}-\sqrt3)/\sqrt3$, the vector $(\sqrt3/2)(x_4-G)$, and the six vectors $\sqrt{1+d_{ij}^2}\,(u_i-u_j)$. At the reference state (2) gives $\|\Phi_*\|<\sqrt8 A<0.05658$. The disk argument above also holds with $10^{-3}$ in place of $10^{-4}$.

The squared change in the outer residuals and the centroid vector is at most $\|\Delta x\|^2$ by the reverse triangle inequality and the centered inertia identity used in R-041A. For the field residuals the perturbed lengths are at most $\sqrt3+\sqrt2\,10^{-3}$. The scalar weight $\sqrt{1+|z|^2}$ is 1-Lipschitz, and the largest reference field difference is $2A/\sqrt3$. Applying the incidence bound to the change in $u$ and then the change in weight gives a field residual change of norm at most $4.01\|\Delta u\|+0.047\|\Delta x\|$. Combine the velocity, geometry and first field term in quadrature and add the second field term by the triangle inequality. This gives $\|\Phi-\Phi_*\|\le(4.01+0.047)\delta<4.06\delta$ for $\delta>0$, with equality of the states at zero. Hence
$$
 \mathcal H+3/2 < (0.05658+0.00406)^2/2 <0.00184<7/90 .
$$
R-041A guarantees the same interior label at all times. Its identity gives $|d_{ij}-\sqrt3|<\sqrt{6(0.00184)}<0.106$ for each outer edge and $|x_4-G|<\sqrt{8(0.00184)/3}<0.071$. These absolute shape bounds allow dephasing and energy exchange. All-time closeness proportional to the disturbance size in the full phase space remains open. [Exact hull barrier and identity](CP-007A-hull.md) · [Review and arithmetic checks](../reviews/CP-007A.md)
