# Restart from CP-003

Read [the checkpoint](CHECKPOINT.md) and [R-009 and R-010](proofs/CP-003.md). Q-005 is settled for four free planar sites, including the hull boundaries. Below the crossing the triangle with its central fourth site minimizes. Only that shape and the square tie at the crossing. Above it the square minimizes.

**Next question · Q-006.** Bound the energy barrier at $t_*$. Work with continuous paths of centered unit-inertia shapes joining the triangle and center to a square. Allow either orientation and any labeling at the endpoints. Along a path $x(s)$ the best energy after scaling each configuration is $-F_{t_*}(x(s))^2/2$. The barrier is the infimum over paths of their maximum energy above $-3/2$.

1. Construct a continuous path and bound its maximum energy. If coordinates are linearly interpolated before normalization, check that their inertia stays positive.
2. Bound the reward where a site first leaves the triangle interior. The triangle proof gives explicit bounds for barycentric support of size one or two. Account for a degenerate outer triangle at first exit.
3. Record both bounds and their gap. An optimal path requires a matching lower bound over all paths.

The model and the static energy allow coincident sites. A continuous path of configurations for Q-006 requires no choice of a gradient-flow continuation at a collision. [M-002](models/M-002.md) · [Independent review and source scope](reviews/CP-003.md)

In the Relational Geometry Lab checkout on VPS3, verify the branch with `git status --short --branch` and replay the numerical baseline with `python3 -m unittest discover -s tests -v`. CP-003 itself is an analytic proof.
