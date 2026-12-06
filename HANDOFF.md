# Math handoff · CP-007B · 2026-12-06 UTC

## Prompt for a fresh math session

> In Relational Geometry Lab, continue Q-031 from CP-007B in a research checkout. At amplitude $A=0.02$, can you prove that every centered disturbance of size $\delta\le10^{-6}$ stays within $100\delta$ of the wave for some explicit time longer than 150 model units in both directions? Allow a spatial rotation at each observation. Keep the wave phase and internal polarization fixed.

On VPS3, the website has its own session. Start the math checkout from current `origin/main` and check `git worktree list` before editing. The merged research baseline is `3b54f6d`. There is also a local `research/cp008-specified-wave` worktree with an uncommitted interval-arithmetic draft in `experiments/cp008_interval.py`. Inspect that work before implementing phase enclosures. [Merged CP-007B](https://github.com/monostronomy/RELATIONAL_GEOMETRY_LAB/pull/10) · [Checkpoint](CHECKPOINT.md)

## What the next proof can use

For the specified M-003 wave, $s$ is elapsed model time and $\delta$ is the initial Euclidean distance over all centered positions, fields and velocities. The tracking estimates apply at every starting phase. [Specified orbit and shooting bracket, R-041B](proofs/CP-007A-wave.md#r-041b--an-explicit-shooting-bracket)

| Comparison | Proven bound |
| --- | --- |
| Spatial orientation fixed | All allowed disturbances stay within $100\delta$ through $\lvert s\rvert\le99.9$. At $s=99.99$, some starting phase admits arbitrarily small disturbances that exceed $100\delta$ through spatial spin. [Lower bound, R-041D](proofs/CP-007B-tracking.md) · [Obstruction, R-041E](proofs/CP-007B-spin.md) |
| Spatial orientation aligned | All allowed disturbances stay within $87\delta$ through $\lvert s\rvert\le150$. At each observation the same rotation acts on reference spatial positions and velocities. The internal field and its velocity are compared directly at the reference time. [Rotating-frame proof, R-041D](proofs/CP-007B-tracking.md#the-nonlinear-remainder-in-the-rotating-frame) |
| Triangle shape for all time | Even for disturbances up to $10^{-3}$, label four stays inside the triangle. Edge contact costs $7/90$ above the resting energy. The energy bound allows the wave to drift in phase. [Sharp threshold, R-041A](proofs/CP-007A-hull.md) |

## First calculation

1. Start with equations (2) and (3) of R-041D. At 150, they close the bootstrap $D\le5e^{0.019\lvert s\rvert}\delta$ for the error measured in the rotating frame. The term containing $540\delta^2$ in (2) accumulates nonlinear forcing. The last conversion back to physical velocity adds at most $1.01\delta$. [Equations and constants](proofs/CP-007B-tracking.md#the-nonlinear-remainder-in-the-rotating-frame)
2. Test a larger endpoint against **both** the bootstrap and the final $100\delta$ limit. If a bound fails, identify the first inequality that loses control. A proof can then target that coefficient or its growth over a period. If the return-map approach is used, EXP-003 supplies floating-point starting values. It still needs validated shooting and phase enclosures, control of the nonlinear remainder on nearby conserved levels, and conversion back to this same distance. [Recorded data](data/EXP-003.json) · [Finite-order argument](proofs/CP-006-arbitrary-order.md) · [Normalization estimates](proofs/CP-007-effective.md)
3. Record the explicit time reached, the allowed rotation, both time directions and all starting phases. Include reproducible numerical inequalities and an independent proof check. If the target stays open, record exactly which estimate failed. Keep the checkpoint, ledger and README synchronized with the result. [Research instructions](AGENTS.md)

## Verify the baseline

From the research checkout root, the suite passes 23 tests at CP-007B. [Verification record](reviews/CP-007B.md)

~~~sh
python3 -m unittest discover -s tests -v
~~~

Replay the exact rational arithmetic from REV-006B. The expected output is `Certified scalar inequalities for the 99.9 and 150 time bounds.`

~~~sh
sed -n '/^~~~python$/,/^~~~$/{ /^~~~/!p; }' reviews/CP-007B.md | python3 -
~~~

Two independent Codex research contexts checked the handwritten proofs. Proof-assistant verification and Q-018, full all-time orbital stability for general disturbances, remain open. The earlier almost-every-amplitude theorem leaves the arithmetic of the specific amplitude $A=0.02$ undetermined. [Review](reviews/CP-007B.md) · [Generic amplitude theorem](proofs/CP-007-generic.md)

Other open directions are the physical rational-shear coefficient in Q-027, an informational selection law in FAIL-003 and a collision law for M-002. [Q-027](proofs/CP-007-resonance.md) · [FAIL-003](proofs/CP-005-realization.md) · [Collision example](proofs/CP-005-flow.md)
