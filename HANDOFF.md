# Restart from CP-004

Read [CHECKPOINT.md](CHECKPOINT.md) and [R-012](proofs/CP-004.md). Q-006 is complete. An exact algebraic expression gives the energy barrier between the equilateral triangle with its center and the square. An optimal crossing passes through a convex kite with unequal vertical heights. [Review and numerical enclosures](reviews/CP-004.md)

**Next question · Q-007.** At $t_*$, what are the signs of the Hessian eigenvalues at this kite? Determine whether it has exactly one unstable shape direction, and which deformations raise or lower the energy.

1. Use the unique root $\eta$ from R-012 to reconstruct the four sites, center them, normalize inertia to one and multiply by their unit-inertia reward to obtain the optimal scale.
2. Work inside the strict convex chamber. Verify stationarity of the full objective and compute its second variation. Remove translations, identify the rotation and radial modes, and split the remaining four-dimensional shape space using reflection symmetry.
3. Certify the signs, including any additional zero modes. Compare the unstable directions with the path through the kite.

The active model assumes planar Euclidean distances, width and the calibrated M-002 objective. The local calculation takes place in a smooth region of that objective. [M-002](models/M-002.md)

In the Relational Geometry Lab checkout on VPS3, run `git status --short --branch` and `python3 -m unittest discover -s tests -v`. The suite includes the CP-004 rational inequalities and the CP-002 numerical replay.
