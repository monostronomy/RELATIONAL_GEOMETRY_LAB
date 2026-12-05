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

## Initial research state

**Current checkpoint.** CP-005 constructs a four-site model in which a wave changes the triangle that supports it. A circulating wave holds the triangle at an amplitude-dependent radius. A standing wave makes the radius oscillate twice per field cycle. A separate tensor example shows that identical finite wire distances and three-site shared-label prices can give different four-site prices. The mechanisms that select a Euclidean spectral flat remain open. [Results, proofs and open questions](CHECKPOINT.md)

The founding research ledger records checkpoint **CP-001**. The following are starting results and baseline constructions, not claims of unprecedented mathematics.

| ID      | Finding                                                                                                                | Status at CP-001                                      |
| ------- | ---------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| R-001   | Euclidean-compatible binary-wire prices determine a finite geometry up to isometry.                                    | Application of established results                    |
| R-002   | Under the assumptions of M-001, positive, purely attractive price-dependent diffusion collapses to consensus.          | Derived; known consensus-type behavior                |
| R-003   | M-001 admits a coordinate-independent Gram matrix formulation.                                                         | Derived; standard matrix algebra                      |
| R-004   | Four-site common-label prices cannot universally be represented as a fixed linear combination of pairwise wire prices. | Derived; elementary consequence of the mean-width law |
| EXP-001 | A numerical experiment illustrates the collapse of a three-site geometry under M-001.                                  | Computational experiment                              |

The initial model's failure to sustain nontrivial geometry is retained as a constraint on subsequent investigations. R-004 motivates the examination of collective interactions, but does not establish that collective prices contain information beyond the complete Euclidean distance matrix or that they automatically generate stability.

**Question carried forward from CP-001:** Can collective informational constraints, competing interactions, or conservation mechanisms support nontrivial persistent geometry? CP-002 gives a locally attracting triangle in M-002. CP-003 determines exactly when that triangle also minimizes globally.

See the [research ledger](relational_geometry_research_ledger.md) for definitions, assumptions, derivations, limitations, and reproduction code. Later checkpoints may supersede the initial research state summarized here.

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

Use `CHECKPOINT.md` as the compact entry point for a new research session. Update it after each substantive research cycle with current objectives, accepted working assumptions, relevant results, unresolved questions, and exact paths to supporting material. Preserve historical checkpoints and decisions through version control.

The intended repository layout is below. The project may begin with the README and research ledger alone, expanding this structure as research accumulates.

```text
relational-geometry-lab/
├── README.md
├── AGENTS.md
├── RESEARCH_CHARTER.md
├── RESEARCH_INTEGRITY.md
├── CHECKPOINT.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CITATION.cff
├── SECURITY.md
├── LICENSE
├── LICENSES/
│   ├── MIT.txt
│   ├── CC-BY-4.0.txt
│   └── CC0-1.0.txt
├── THIRD_PARTY_NOTICES.md
├── relational_geometry_research_ledger.md
├── sources/
├── foundations/
├── models/
├── proofs/
├── conjectures/
├── counterexamples/
├── experiments/
├── data/
├── visualizations/
├── reviews/
├── failures/
└── speculation/
```

### Continue the research

Read the current checkpoint, consult the relevant source and dependency files, and choose a bounded research question. Develop a construction, attempt a proof, investigate a counterexample, or run a reproducible experiment. Review the result critically, record its limitations, and update the checkpoint.

If the standalone checkpoint has not yet been created, begin with CP-001 in the founding research ledger. Follow `AGENTS.md` once the agent operating instructions have been installed.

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

