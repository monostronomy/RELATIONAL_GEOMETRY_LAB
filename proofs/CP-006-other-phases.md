# R-033 · The transverse phases of the standing-wave return

**DERIVED · Q-023.** For the R-024 standing wave let $A=f(0)$, and use the half-period return followed by internal rotation through $\pi$. After fixing energy and both spins and removing the three symmetry directions, the return has nine positive-frequency branches, counted with multiplicity, and their conjugates. Write the positive multipliers as $\exp(2\pi i\theta_j(A))$. Their phases in turns are $\theta_j(0)+c_j A^2+O(A^4)$ with the following continuous representatives.

| Branch | Multiplicity | $\theta_j(0)$ | $c_j$ |
| --- | ---: | ---: | ---: |
| Spatial shear | 2 | $1/8$ | $1555/84816$ |
| Spatial breathing | 1 | $\sqrt2/8$ | $91\sqrt2/1488$ |
| Outer-centroid displacement | 2 | $\sqrt2/8$ | $4643\sqrt2/10416$ |
| Outer field parallel to the wave | 2 | $\sqrt7/4-1/2$ | $-48077\sqrt7/296856$ |
| Outer field perpendicular to the wave | 2 | $\sqrt7/4-1/2$ | $-193\sqrt7/5208$ |

In particular, for each fixed integer combination with unequal total numbers of positive and negative factors, its phase sum is nonintegral at all sufficiently small nonzero amplitudes. The amplitude interval can depend on the combination. This concerns the full centered model. [Standing wave and clock](CP-005-standing.md) · [Neutral modes and conserved levels](CP-005-floquet.md) · [Shear correction](CP-006-detuning.md)

## Invariant blocks before reduction

Along the standing wave let $r$ be the radius, $f$ its scalar field, $\xi$ its fixed unit polarization, and $\tau=\Omega(A)s$ its phase. R-027 gives two identical unit-mass triples consisting of one shear, one outer-centroid displacement and one outer internal field parallel to $\xi$. In physical time their diagonal stiffnesses are $1-1/(2r)+4f^2/3$, $1+16f^2/3$ and $4+10r^2$. The shear and displacement both couple to the field, with stiffnesses $2\sqrt{2/3}\,rf$ and $4\sqrt{2/3}\,rf$, respectively.

Spatial breathing and the collective parallel field form the linearization of R-017. The unit-mass variables are $\sqrt3\,\delta r$ and $\delta f$. Differentiating the radial and field equations gives the physical-time stiffness

$$
\begin{pmatrix}1+4f^2/3&8rf/\sqrt3\\8rf/\sqrt3&4+4r^2\end{pmatrix}.
$$

For the two outer-label field modes perpendicular to $\xi$, the first variation of every squared field difference vanishes. There is consequently no spatial forcing. The graph Laplacian preserves the plane of labels with fourth entry zero and outer sum zero, where it acts as $4+10r^2$. The perpendicular modes thus obey two identical scalar oscillator equations with that stiffness. The perpendicular collective field and the spatial rotation supply the two angular neutral blocks. The breathing/parallel collective block contains the time-phase neutral block. R-025 shows that all the remaining modes persist on the transverse return section. Using these unreduced equations also avoids taking a rotation quotient at the zero-field equilibrium.

At $A=0$ each target positive full-period multiplier is simple inside its own scalar, two-coordinate or three-coordinate block. In the triple the phase frequencies are $1/4$, $1/\sqrt8$ and $\sqrt7/2$. In the breathing block the target frequency is $1/\sqrt8$ and its partner has frequency one. Distinct blocks can share an eigenvalue at $A=0$ because they remain invariant for every $A$. In each block R-024 gives analytic coefficients and period. The simple target multiplier and a local Floquet exponent therefore vary analytically, and R-025 gives a real exponent for small real $A$. Reversing $A$ conjugates the linearization by reversal of the internal variables, so each simple branch is even in $A$.

## The second-order shift

Write $a>0$ for a target's unperturbed frequency in $\tau$ and use its unreduced representative, including $a=\sqrt7/2$ for a high internal mode. The diagonal stiffness in phase is $a^2+A^2 S(\tau)+O(A^4)$. Suppose a partner of phase frequency $v$ has coupling $A b\cos\tau+O(A^3)$. For a solution with carrier $e^{i(a+dA^2+O(A^4))\tau}$, normalize the mean of its periodic target component to one. The partner has zero constant-order component. Its first-order periodic coefficient is

$$
-\frac{b}{2}\left(\frac{e^{i\tau}}{v^2-(a+1)^2}
                    +\frac{e^{-i\tau}}{v^2-(a-1)^2}\right).
$$

Indeed, $(\partial_\tau+ia)^2+v^2$ applied to this expression gives $-b\cos\tau$. There is no homogeneous periodic partner at the target multiplier. The average of the target equation at order $A^2$, including feedback from each partner, gives

$$
2ad=\langle S\rangle-\sum_v \frac{b^2}{4}D(a,v),\qquad
D(a,v)=\frac{2(v^2-a^2-1)}{(v^2-a^2-1)^2-4a^2}.
\tag{1}
$$

Here $D$ is the sum of the two reciprocals in the previous display. The oscillatory part of the diagonal stiffness makes no contribution to this average. The formula applies to the first-order response of every partner independently since the zero-amplitude matrices are diagonal. [Periodic-factor derivation for shear](CP-006-detuning.md#phase-perturbation-over-the-full-field-period)

For the half return the continuous square root of the full multiplier has the sign at $A=0$ determined by the compensating rotation. The full-period operator is the square of the compensated half-period operator, by symmetry. At $A=0$ the half-turn sign is positive on spatial sites and negative on internal field displacements and velocities. Thus the half phase is $a/2$ on a spatial branch and $a/2-1/2$ on a high field branch, with correction $c_j=d/2$ in both cases.

For arithmetic, R-024 gives $\Omega(A)^2=8+\sigma A^2+O(A^4)$, $\sigma=-488/93$, $r=1+A^2 R+O(A^4)$ with $\langle R\rangle=-2/3$, and $f=A\cos\tau+O(A^3)$. If the physical diagonal stiffness is $8a^2+A^2 k(\tau)+O(A^4)$, then

$$
\langle S\rangle=\frac{\langle k\rangle-a^2\sigma}{8}.
$$

The three physical corrections $k$ for breathing, centroid displacement and either high field are $(4/3)\cos^2\tau$, $(16/3)\cos^2\tau$ and $20R$. The nonzero $b$ in (1) are the coefficients of $rf$ in the physical coupling divided by eight. This gives the following exact inputs and net corrections. In the partner column each entry lists $(v^2,b^2,D(a,v))$.

| Target | $a^2$ | $\langle S\rangle$ | Partner entries | $2ad$ |
| --- | ---: | ---: | --- | ---: |
| Breathing | $1/8$ | $41/248$ | $(1,1/3,16/31)$ | $91/744$ |
| Outer-centroid displacement | $1/8$ | $103/248$ | $(7/4,1/6,-80/7)$ | $4643/5208$ |
| Parallel outer field | $7/4$ | $-193/372$ | $(1/16,1/24,-1376/57)$ and $(1/8,1/6,48)$ | $-48077/21204$ |
| Perpendicular outer field | $7/4$ | $-193/372$ | none | $-193/372$ |

Dividing the last column by $4a$ gives the stated $c_j$. The shear value is half the full-period coefficient of R-027. The multiplicities give nine branches and their nine conjugates. The six neutral directions have already been accounted for.

## Integer phase combinations

Assign an integer $k_j$ to each positive-frequency transverse branch, with negative-frequency occurrences counted negatively. Denote the sums over the two shears, the three spatial frequency-one modes and the four high internal modes by $k_s,k_r,k_w$. At $A=0$, integrality of $\sum_j k_j\theta_j(0)$ requires

$$
k_s/8+(\sqrt2/8)k_r+(\sqrt7/4-1/2)k_w\in\mathbb Z .
$$

The numbers $1,\sqrt2,\sqrt7$ are rationally independent, for example by their independent sign conjugations in $\mathbb Q(\sqrt2,\sqrt7)$. Hence $k_r=k_w=0$ and $k_s\in8\mathbb Z$. If the total count $\sum_j k_j$ is nonzero, this forces $k_s\ne0$. The coefficient of $A^2$ in the phase sum has the form

$$
\frac{1555}{84816}k_s+q_r\sqrt2+q_w\sqrt7,\qquad q_r,q_w\in\mathbb Q .
$$

The split branches can change $q_r$ and $q_w$. Independence prevents either term or their sum from canceling the nonzero rational shear contribution. For this fixed combination the $O(A^4)$ remainder is dominated by its quadratic shift at sufficiently small nonzero $A$. If its initial phase was already nonintegral, continuity suffices. The conclusion also holds simultaneously for any fixed finite list by taking the smallest of its amplitude bounds. It supplies no uniform bound across combinations of unbounded degree.
