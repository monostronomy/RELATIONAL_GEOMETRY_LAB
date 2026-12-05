# R-013 · One unstable shape direction at the barrier kite

**DERIVED.** At its energy-minimizing scale, the critical kite of R-012 is a stationary point of the four-site objective at the crossing. On the six-dimensional centered space its Hessian has four positive eigenvalues, one negative eigenvalue and one zero eigenvalue. Rotation spans the kernel. Dilation has eigenvalue one. Among the four remaining shape modes, the two that break the kite's reflection symmetry raise the energy to second order. Of the two that preserve it, one raises the energy and one lowers it. The optimal path of R-012 descends on both sides of the kite. Its tangent there differs from the negative eigenline. [Objective and metric](../models/M-002.md) · [Kite and path](CP-004.md)

## Centering, scale and rotation

Use the positive constants $a,b,\rho=b/a$ and root $\eta$ of DEF-007 and R-012. Before centering, put the horizontal sites at $(-1,0),(1,0)$ and the other two at $(p,x),(q,-y)$. At the critical kite $p=q=0$ and $x>y>0$ are determined by

$$
L=\frac{2}{2-\eta},\qquad V=\frac{(2\eta-1)(2-\eta)}{4\eta},\qquad
x=\frac L2(1+\sqrt{1-4V}),\qquad y=L-x .
$$

The kite is strictly convex. In a neighborhood, its four side lengths have weight $a$ and its two diagonals have weight $b$. Write $N=F/a$ and $D=4I$ in these coordinates. Summing the distances and squared distances gives

$$
\begin{aligned}
N={}&\sum_{s=\pm1}\left(\sqrt{(p+s)^2+x^2}+\sqrt{(q+s)^2+y^2}\right)
       +\rho\left(2+\sqrt{(p-q)^2+(x+y)^2}\right),\\
D={}&8+3x^2+2xy+3y^2+3p^2-2pq+3q^2 .
\end{aligned}
$$

Subtract the centroid of the four displayed sites, then rotate by an angle and multiply by $r>0$. This gives smooth coordinates on the centered space near the kite. The endpoints of the chosen diagonal determine its direction, midpoint and half-length $r$. Rotation drops out of the objective, and completing the square gives

$$
E_{t_*}=\frac D8\left(r-\frac{4aN}{D}\right)^2+e,\qquad e=-2a^2 N^2/D .
$$

The physical configuration uses $r_*=4aN/D$ at the critical shape. Equivalently one centers the four sites, divides by $\sqrt I$ and multiplies by the reward of this unit-inertia shape. R-012 proves that the derivatives of $N/\sqrt D$ in $x,y$ vanish there. Reflection in the vertical axis combined with exchange of the horizontal labels fixes $x,y$ and sends $(p,q)$ to $(-p,-q)$. The two lateral derivatives therefore also vanish. These facts prove stationarity in all centered directions.

For a centered displacement $h$ of the physical configuration $P$, put $h_{ij}=h_i-h_j$, $d_{ij}=|P_i-P_j|$ and $u_{ij}=(P_i-P_j)/d_{ij}$. The ordinary second derivative in the model metric is

$$
D^2E_{t_*}(P)[h,h]=\sum_i|h_i|^2-
 \sum_{i<j}\frac{w_{ij}}{d_{ij}}\left(|h_{ij}|^2-(u_{ij}\cdot h_{ij})^2\right),
$$

where $w_{ij}$ is the side or diagonal weight. This follows by twice differentiating each positive length. Homogeneity of $F$ gives $D^2F(P)P=0$ by differentiating its degree-zero gradient along the ray. Thus $P$ itself has Hessian eigenvalue one. Rotating $P$ gives a family of stationary points, so its infinitesimal rotation lies in the kernel. Removing the positive square in the completed energy and removing rotation leaves precisely the Hessian of $e$ in the four shape coordinates. In the uncentered space the two translations are further zero modes.

## The two reflection blocks

Set $G=N/D$, $X=\sqrt{1+x^2}$, $Y=\sqrt{1+y^2}$ and $w=(3x+y,x+3y)^\top$, all evaluated at the critical kite. For shape indices $i,j$, stationarity gives $N_i=G D_i/2$. Differentiating $e$ yields

$$
\frac{e_{ij}}{4a^2G}=\frac G2 D_{ij}-N_{ij}-\frac{G}{4D}D_iD_j .
$$

The mixed derivatives between the two reflection types vanish. In the even coordinates $(x,y)$ and the odd coordinates $(p,q)$, respectively, the two blocks after division by $4a^2G>0$ are

$$
\begin{aligned}
Z&=\begin{pmatrix}3&1\\1&3\end{pmatrix}-ww^\top/D,\\
B_{\rm even}&=GZ-2\operatorname{diag}(X^{-3},Y^{-3}),\\
B_{\rm odd}&=G\begin{pmatrix}3&-1\\-1&3\end{pmatrix}
 -2\operatorname{diag}(x^2/X^3,y^2/Y^3)
 -\frac{\rho}{x+y}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
\end{aligned}
$$

For instance each upper side has second derivative $X^{-3}$ in $x$ and $x^2X^{-3}$ in $p$. The vertical diagonal contributes $1/(x+y)$ on the difference of the two lateral displacements. These formulas give the quadratic energy change for every shape displacement after the optimal size is chosen.

Here are rational bounds certifying the signs. Finite decimals in inequalities stand for exact rationals. The enclosures $0.60246<\eta<0.60248$ and $0.6403<\rho<0.6404$ follow from REV-002 and REV-003. The displayed formulas for $L,V$ give $1.4310<L<1.4312$ and $0.1188<V<0.1189$. Substitution, using $y=L(1-\sqrt{1-4V})/2$ and squaring positive endpoints for each radical, gives

$$
1.233<x<1.235,\quad 0.196<y<0.199,\quad
1.587<X<1.590,\quad 1.018<Y<1.020 .
$$

Consequently $13.15<D<13.19$ and $0.560<G<0.566$ using $N=2(X+Y)+\rho(2+x+y)$. With these bounds the even entries obey

$$
\begin{aligned}
(B_{\rm even})_{11}&>3(0.560)-2/1.587^3
 -0.566(3(1.235)+0.199)^2/13.15>0.52,\\
(B_{\rm even})_{22}&<3(0.566)-2/1.020^3<-0.18 .
\end{aligned}
$$

The determinant is negative. For the odd block, the two diagonal entries exceed $0.46$ and $1.15$, respectively. The lower bounds are $3(0.560)-2(1.235)^2/1.587^3-0.6404/(1.233+0.196)$ and $3(0.560)-2(0.199)^2/1.018^3-0.6404/(1.233+0.196)$. Its off-diagonal entry $-G+\rho/(x+y)$ lies between $-0.13$ and $0$. These comparisons make the odd block positive definite. They prove the stated signature and exclude any further kernel.

## The downhill direction and the crossing path

With the base held horizontal and size optimized, varying $y$ alone lowers energy to second order in either sign, while varying $x$ alone raises it. The physical negative eigenline also changes the two heights with opposite signs. To see which metric determines this line, let $S(x,y)$ denote the centered, even configuration with unit base half-length. It has squared norm $D/4$. At the stationary shape, differentiating $r_*=4aN/D$ gives $\partial_i r_*=-r_*D_i/(2D)$. Thus differentiating $r_*S$ removes the radial component of $r_*\partial_i S$. The even displacements are already orthogonal to the odd rotational generator. Their induced metric is $r_*^2Z/4$, since the unscaled centered coordinate derivatives have Gram matrix $\left(\begin{smallmatrix}3&1\\1&3\end{smallmatrix}\right)/4$ and $D_{(x,y)}=2w$. In particular $Z$ is positive definite.

The negative line therefore solves $B_{\rm even} d=\mu Z d$ for some $\mu<0$. Here $Z_{12}=8(1-xy)/D>0$ by the height bounds. The first row is

$$
\bigl((B_{\rm even})_{11}-\mu Z_{11}\bigr)d_x+(G-\mu)Z_{12}d_y=0 .
$$

Both coefficients are positive, so $d_xd_y<0$. This statement refers to the positive heights above and below the base in the local coordinates.

For the path in R-012 let $v=y/(x+y)$ and write $x=(1-v)L$, $y=vL$. Its $L(v)$ minimizes $e$ at fixed $v$. At the critical point $e_{LL}>0$ because R-012 gives a strictly negative second derivative for the reward in the compact coordinate $X$ used there, whose derivative with respect to $L$ is positive. The change $(L,v)\mapsto(x,y)$ has determinant $L>0$. Since the even determinant is negative, differentiation of $e_L(L(v),v)=0$ gives

$$
\frac{d^2}{dv^2}e(L(v),v)=e_{vv}-e_{Lv}^2/e_{LL}<0 .
$$

Thus the optimized path has a strict quadratic energy maximum at the kite. Its tangent $t$ is Hessian-orthogonal to the fixed-$v$ length variation $u=(x,y)^\top/L$. To see that $t$ differs from the negative eigenline, observe that $Zu=8w/(DL)$. Consequently $u$ would be a generalized eigenvector of $(B_{\rm even},Z)$ only if

$$
\frac{x}{X^3(3x+y)}=\frac{y}{Y^3(x+3y)} .
$$

The first ratio is less than $1.235/[1.587^3(3(1.233)+0.196)]<0.080$. The second is greater than $0.196/[1.020^3(1.235+3(0.199))]>0.100$. If $t$ were a negative eigenvector, its Hessian-orthogonality to $u$ would imply metric-orthogonality as well. Self-adjointness on this two-dimensional space would then make $u$ the other eigenvector, contrary to the strict ratio bounds. The calculation determines local energy changes. The eventual destinations of the two branches of the unstable gradient trajectory remain open.
