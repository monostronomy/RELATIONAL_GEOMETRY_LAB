# RELATIONAL GEOMETRY LAB

**An open laboratory for mathematical discovery at the intersection of information, algebra, geometry, harmonics, and emergence.**

![Research status: exploratory](https://img.shields.io/badge/research-exploratory-59636e)
[![Code: MIT](https://img.shields.io/badge/code-MIT-59636e)](https://spdx.org/licenses/MIT.html)
[![Research: CC BY 4.0](https://img.shields.io/badge/research-CC%20BY%204.0-59636e)](https://creativecommons.org/licenses/by/4.0/)
[![Data: CC0 1.0](https://img.shields.io/badge/data-CC0%201.0-59636e)](https://creativecommons.org/publicdomain/zero/1.0/)

## Purpose

Relational Geometry Lab (RGL) is an independent, human-directed, AI-assisted mathematical research project investigating whether geometrical structure can arise from algebraic and informational relationships, and whether that structure can, in turn, influence harmonic interactions in ways that support persistent, nontrivial organization.

> Can geometry emerge from informational relationships rather than exist as an independently imposed background? If so, what happens when the resulting geometry feeds back into the relationships that generated it?

The laboratory is an experiment in both mathematics and the process of mathematical discovery. It brings together human curiosity, autonomous research agents, symbolic reasoning, numerical experimentation, formal verification, and independent criticism within a persistent, reproducible research environment.

The aim is not to defend a predetermined theory. It is to discover what becomes mathematically possible when these ideas are investigated together.

## Current research · CP-007B · December 6, 2026

At standing-wave amplitude $A=0.02$, every centered disturbance of size $\delta\le10^{-6}$ stays within $100\delta$ of the wave for **99.9 model time units** in either direction, more than 44 full periods. At time **99.99**, a disturbance that adds a tiny rotation and spin can defeat that guarantee by turning the entire triangle. If the triangles' orientations are aligned at each comparison time, tracking within $87\delta$ is guaranteed through **150** units at the same wave phase. Full orbital stability for all time remains open. [Tracking proof](proofs/CP-007B-tracking.md) · [Spatial-spin obstruction](proofs/CP-007B-spin.md) · [Independent review](reviews/CP-007B.md)

For disturbances up to $10^{-3}$, the fourth site stays inside the triangle for all time. The exact energy needed for that site to touch an edge is $7/90$ above the resting triangle. [Specified orbit and distortion bounds](proofs/CP-007A-wave.md) · [Edge contact and equality case](proofs/CP-007A-hull.md)

A standing wave makes a triangle expand and contract twice per field cycle in the four-site model M-003. How long can that motion survive a disturbance that distorts the triangle or changes its field? At almost every sufficiently small wave amplitude, a disturbance stays close for a time that grows faster than every fixed inverse power of its size. Within the equilateral family, it stays close for all time. Time is measured in the model's dimensionless units. Distance to the standing wave allows changes of wave phase and orientation. [Model and assumptions](models/M-003.md) · [Standing-wave construction](proofs/CP-005-standing.md)

| Disturbance and wave | What has been proved |
| --- | --- |
| Any centered disturbance, at almost every sufficiently small fixed amplitude $A$ | For every $0<p<1/6$, a disturbance of size $\delta$ stays within $C\delta$ for at least $\exp(c\delta^{-p})$ time in both directions. The excluded amplitudes have zero Lebesgue measure. The constants depend on $A,p$. [Frequency bound](proofs/CP-007-generic.md) · [Time estimate](proofs/CP-007-effective.md) |
| Any centered disturbance, at **every** sufficiently small fixed amplitude | There is a time bound $c_A\delta^{-N(A)}$, including at exactly resonant waves. An elementary proof gives $N(A)=\lfloor a A^{-1/2}\rfloor$. An arithmetic refinement raises the power of $1/A$ to any number below $2/3$ and above zero. The allowed disturbance size depends on the wave. [All-amplitude bound](proofs/CP-007-cutoff.md) |
| The triangle stays equilateral and the three outer sites carry the same internal field | Every sufficiently small standing wave is orbitally stable for all time within this family. The energy, spatial spin, internal spin and polarization can all change. [Radial stability](proofs/CP-006-twist.md) · [Polarization and spin](proofs/CP-006-polarization.md) |

**What happens at an exceptional amplitude?** The two modes that shear the triangle stay locked to each other. At some wave amplitudes their common phase completes a rational fraction of a turn. If its reduced denominator is $q$ in the sequence studied, the first pure shear interaction that can change total shear action has Hamiltonian degree $q$. Triangle symmetry allows such terms. Their actual coefficients in M-003 are still unknown. [Shear frequency shift](proofs/CP-006-detuning.md) · [First possible interactions](proofs/CP-007-resonance.md)

**What is the evidence?** EXP-003 integrates two three-mode variational systems at four amplitudes and two resolutions. They reproduce the predicted shifts of all five distinct frequencies. Separate tests compare both systems with the full forces on the four sites and fields. The confinement times come from the mathematical proofs. All-time stability under a general shape change (Q-018) and a rule that selects Euclidean geometry from informational relations (FAIL-003) remain open. [Experiment and measurements](reviews/CP-006.md) · [Latest mathematical review](reviews/CP-007.md) · [Checkpoint](CHECKPOINT.md) · [Next investigation](HANDOFF.md)

### Earlier results

- In the competing width-and-pair model, four sites switch between an equilateral triangle with a central site and a square at pair weight $t_*\approx0.737399$. At the crossing the least energy rise is about $0.0177475$. The barrier kite's two downhill paths reach the two different minima, and every descent from distinct sites converges to a single labeled configuration. [Transition](proofs/CP-003.md) · [Barrier](proofs/CP-004.md) · [Downhill paths](proofs/CP-005-destinations.md) · [Convergence](proofs/CP-005-convergence.md)
- Compatible tensor systems can share all finite planar wire distances and all triple shared-label prices while assigning different prices to the four-site label. Another compatible system gives wire distances that fail the Euclidean test. [Four-site price gap](proofs/CP-005-realization.md) · [Non-Euclidean example](proofs/CP-005-prices.md)
- Circulating internal fields contract the triangle and are orbitally stable at every finite amplitude. Small standing waves have 24 linear Floquet multipliers of modulus one. CP-006 investigates their nonlinear motion. [Circulating wave](proofs/CP-005-amplitude.md) · [Linear standing-wave analysis](proofs/CP-005-floquet.md) · [Checkpoint history](CHANGELOG.md)

## Research direction

```mermaid
flowchart LR
    I[Information] --> A[Algebra]
    A --> G[Geometry]
    G --> H[Harmonics]
    H -. Proposed feedback .-> I
    H -. Investigate .-> E[Emergent organization]
    G -. Investigate .-> E
```

*This diagram represents a research program, not a proven mathematical or physical mechanism.*

The laboratory explores:

- Tensor algebra, tensor networks, and the asymptotic spectrum of tensors.
- Spectral prices, collective information-sharing costs, and relational geometry.
- Metric spaces, convex geometry, graph Laplacians, and harmonic analysis.
- Nonlinear dynamical systems, stability, symmetry breaking, and collective interactions.
- Coordinate-independent representations, effective dimensionality, and possible mechanisms of geometric emergence.
- Quantum information, quantum geometry, and potential connections to mathematical physics.

A particular focus is the distinction between **reconstructing geometry from existing relationships** and **generating geometry through an independently defined relational process**. The former is an established mathematical capability. The latter is an open direction for this project.

Speculative ideas about cosmology, consciousness, and higher-dimensional physical structures may inspire research questions, but remain distinct from demonstrated mathematics and empirically supported physics.

## Mathematical starting point

A primary inspiration is the paper:

**OpenAI. *Euclidean geometry in the asymptotic spectrum of tensors*. November 24, 2026.**

The paper establishes a relationship between tensor spectral invariants and Euclidean geometry. On a Euclidean spectral flat, the price of a binary wire between two sites equals their Euclidean distance. A common label with \(q\) possible values, shared among a finite set of sites \(S\) on that flat, has price

$$
H(\Delta_S(q)) = W(S)\log_2 q,
$$

where \(W(S)\) is the Gaussian mean width of the convex hull of the sites, normalized so that a segment has its own length as mean width.

The spectral price is a mathematical invariant. It is not a measured physical energy, force, communication time, or monetary cost. The paper does not establish a mechanism by which physical spacetime emerges, nor does it prescribe the dynamical models explored here.

RGL uses this work as a starting point, alongside established results in convex geometry, distance reconstruction, spectral graph theory, and interacting dynamical systems. The full source proof has not been independently audited by this project.

## Founding results · CP-001

The founding research ledger records checkpoint **CP-001**. The following are starting results and baseline constructions, not claims of unprecedented mathematics.

| ID      | Finding                                                                                                                | Status at CP-001                                      |
| ------- | ---------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| R-001   | Euclidean-compatible binary-wire prices determine a finite geometry up to isometry.                                    | Application of established results                    |
| R-002   | Under the assumptions of M-001, positive, purely attractive price-dependent diffusion collapses to consensus.          | Derived; known consensus-type behavior                |
| R-003   | M-001 admits a coordinate-independent Gram matrix formulation.                                                         | Derived; standard matrix algebra                      |
| R-004   | Four-site common-label prices cannot universally be represented as a fixed linear combination of pairwise wire prices. | Derived; elementary consequence of the mean-width law |
| EXP-001 | A numerical experiment illustrates the collapse of a three-site geometry under M-001.                                  | Computational experiment                              |

Pure attraction in M-001 drove the sites to a single point. CP-002 added a reward for hull width and obtained a locally attracting triangle with a fourth site at its center. CP-003 and CP-004 established when it competes with a square and what it costs to move between the shapes. For R-004 the sites lie on a Euclidean spectral flat, where the wire table determines the hull width. CP-005 also studies finite tensor systems that lack this extra structure. [Founding ledger](relational_geometry_research_ledger.md) · [Width dynamics](proofs/CP-002.md) · [Checkpoint history](CHANGELOG.md)

## Research integrity

Mathematical consistency, originality, computational evidence, formal verification, and physical validity are separate standards. A result satisfying one does not necessarily satisfy the others.

The laboratory uses explicit research classifications:

| Classification   | Meaning                                                                                      |
| ---------------- | -------------------------------------------------------------------------------------------- |
| `SOURCE`         | A result attributed to identifiable external work.                                           |
| `DEFINITION`     | A precisely specified mathematical object or operation.                                      |
| `ASSUMPTION`     | A condition introduced into a construction or model.                                         |
| `DERIVED`        | A result supported by a written derivation or proof, not necessarily independently verified. |
| `CONJECTURE`     | A precise proposition not yet proven.                                                        |
| `EXPERIMENT`     | A reproducible computational observation.                                                    |
| `COUNTEREXAMPLE` | A construction that invalidates a stated proposition.                                        |
| `FAILURE`        | An approach that does not meet its stated mathematical objectives.                           |
| `SPECULATION`    | An idea without sufficient mathematical or empirical support.                                |

For every substantive mathematical contribution:

1. State its assumptions, definitions, dependencies, and scope.
2. Provide an explicit derivation or proof for claimed results, or label the claim as unproven.
3. Examine limiting cases, degenerate configurations, contradictions, and counterexamples.
4. Compare the work against relevant literature before asserting novelty.
5. Preserve reproducible code, parameters, environments, random seeds where applicable, and experiment outputs.
6. Record independent reviews and formal verification separately from the original derivation. Claim formal verification only when the relevant proof has actually passed the verifier, with its assumptions and trusted dependencies documented.
7. Retain failed approaches and superseded results with an explanation of what changed.

Do not present a compelling visualization, an unfamiliar mathematical name, a successful numerical example, or agreement between AI models as evidence of a proven theorem.

## Persistent research memory

The repository, rather than any single conversation or AI model, is the authoritative research record.

Maintain stable identifiers for definitions, sources, models, results, conjectures, experiments, failures, and checkpoints. Record dependencies explicitly so that corrections to an earlier result can be propagated to subsequent work.

The checkpoint indexes the current results and their assumptions. Each completed cycle also updates the current-research section of this README with the finding, its scope, the evidence and the next open question. The ledger and version history preserve earlier decisions. [Checkpoint](CHECKPOINT.md) · [Ledger](relational_geometry_research_ledger.md)

| To find | Start here |
| --- | --- |
| Model definitions and assumptions | [Models](models/) |
| Derivations, proofs and counterexamples | [Proofs](proofs/) |
| Source checks and independent reviews | [Reviews](reviews/) |
| Executable experiments, saved outputs and regression checks | [Experiments](experiments/) · [Data](data/) · [Tests](tests/) |
| Planned public research reader and interactive figures | [Build plan and tickets](project_docs/buildplan.md) · [Acceptance evaluations](project_docs/site-evals.md) |

### Continue the research

Read the checkpoint and handoff for the specific open question, proof dependencies and restart commands. Contributors can reproduce the local research suite from the repository root with Python 3.11 or later. [Handoff](HANDOFF.md) · [Operating instructions](AGENTS.md)

~~~sh
python3 -m unittest discover -s tests -v
~~~

## Human-directed, AI-assisted research

AI systems may generate mathematical constructions, suggest conjectures, derive proofs, implement simulations, review arguments, and search for counterexamples. Human participants establish the research direction, make editorial decisions, evaluate evidence, and determine what is published.

Independent model sessions may serve complementary research roles: exploration, mathematical development, computational investigation, adversarial review, and synthesis. Their outputs are proposals for examination, not automatic authority.

Record material AI involvement and, where available and relevant, the model identifier, execution date, research instructions, tool use, and verification procedure. Preserve enough provenance to reproduce or audit significant claims without requiring publication of private conversations, credentials, or confidential data.

AI involvement does not establish mathematical correctness or originality. Contributors remain responsible for the integrity and licensing of their submissions.

This is an independent project. References to OpenAI or other organizations, researchers, or models identify sources or tools and do not imply affiliation, sponsorship, or endorsement.

## Contributing

Contributions are welcome from mathematicians, physicists, software developers, students, independent researchers, and people who enjoy exploring difficult questions.

Open an issue for a clearly scoped research question, suspected error, relevant publication, proposed conjecture, or reproducible counterexample. Submit a pull request for a derivation, formal proof, simulation, visualization, source reference, or correction.

Reference the relevant research identifiers. State assumptions, include supporting evidence, explain what is new relative to the current repository state, and disclose unresolved issues and relevant AI assistance. Submit only material you have the right to contribute under the applicable license.

Negative results, proof corrections, and counterexamples are as welcome as positive findings. A contribution does not need to claim novelty to be useful.

Do not commit API keys, access tokens, private logs, personal information, or third-party material without appropriate permission.

## Citation and attribution

When citing this project, identify **Relational Geometry Lab**, the applicable result or experiment ID, and the version, release, or commit used. Include a link to the repository and cite the underlying research sources directly where relevant.

Use `CITATION.cff` when available for the maintained citation metadata. Credit individual contributors for their documented contributions, and do not imply that an original cited author endorses the laboratory's interpretations or extensions.

## Licensing

This project adopts a permissive, mixed-license policy to support open science, reuse, and collaboration. Unless an applicable file-level notice or third-party license specifies otherwise, the following licenses apply to original project materials to the extent that the contributors hold the relevant rights.

| Material                                                       | License                                                                                                    |
| -------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| Simulation and research software                               | [MIT License](https://spdx.org/licenses/MIT.html)                                                          |
| Interactive visualizations and applications (source code)      | [MIT License](https://spdx.org/licenses/MIT.html)                                                          |
| Lean formalizations and original proof code                    | [MIT License](https://spdx.org/licenses/MIT.html)                                                          |
| Research papers, written mathematical proofs, and exposition   | [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) |
| Research ledger, documentation, and explanatory visualizations | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)                                                  |
| Original experimental datasets released by the project         | [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/)                                    |
| Third-party publications, datasets, code, and other materials  | Their original licenses and applicable permissions                                                         |

### License application

- **MIT (`MIT`):** Original software and formalization code may be used, modified, and redistributed, including commercially, subject to preservation of the required copyright and license notices.
- **CC BY 4.0 (`CC-BY-4.0`):** Original research writing and documentation may be shared and adapted, including commercially, subject to attribution, a license reference, and identification of changes as required by the license.
- **CC0 1.0 (`CC0-1.0`):** Original datasets designated for release are dedicated to the public domain to the extent legally possible. Scholarly citation remains encouraged, although CC0 does not impose an attribution requirement.

For mixed-content files, apply the appropriate license to each separable contribution (for example, MIT to original executable source code and CC BY 4.0 to accompanying original exposition). Preserve explicit file-level notices and upstream terms. These licenses apply only to rights that can be granted; they do not assert exclusive ownership of mathematical facts, equations, discoveries, or ideas, or create rights in material that is not protected by law.

Third-party materials are excluded from the project's default licensing. Link to external papers unless their terms permit redistribution. Preserve required copyright notices, attribution, and other license conditions when incorporating external code or content. Public accessibility alone does not establish permission to redistribute a work. Record imported materials and applicable terms in `THIRD_PARTY_NOTICES.md`.

The canonical license texts linked above govern the respective grants. Preserve the full license texts and applicable copyright notices in the repository's license files, and distribute them as required when reusing the materials. The root `LICENSE` should identify the mixed-license policy rather than suggest that every file is licensed under MIT alone.

## Research status and limitations

Relational Geometry Lab is exploratory research, not a finished mathematical theory, an established theory of physics, or a peer-reviewed publication. Proofs and models may be incomplete, incorrect, or already known. Publication in this repository does not certify originality, correctness, physical applicability, or independent verification.

All materials are provided subject to their applicable licenses, including their warranty and liability disclaimers.

---

**Follow the mathematics rather than the desired conclusion. Preserve what survives scrutiny, learn from what fails, and leave the research in a state that someone else can continue.**

