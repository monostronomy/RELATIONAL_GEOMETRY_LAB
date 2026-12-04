# MODEL_ROUTING.md — Research execution reference

**Project:** Relational Geometry Lab  
**Verified against public API documentation:** 2026-12-04  
**Status:** Configurable defaults, not a benchmark or an authorization to spend money.

## 1. Select models by research role

Use GPT-6.2 Astra for demanding mathematical investigations. Use GPT-6.2 Sol for routine engineering and documentation. Treat the following as starting recommendations; compare actual results and adjust the routing policy when evidence warrants it.

| Role or task                                                   | API model ID    | Reasoning effort |
| -------------------------------------------------------------- | --------------- | ---------------- |
| Exploratory mathematical discovery                             | `gpt-6.2-astra` | `xhigh`          |
| Formal proof development and difficult derivations             | `gpt-6.2-astra` | `max`            |
| Independent adversarial proof review                           | `gpt-6.2-astra` | `max`            |
| Counterexample search                                          | `gpt-6.2-astra` | `xhigh`          |
| Literature review and synthesis                                | `gpt-6.2-astra` | `high`           |
| Experimental design and interpretation                         | `gpt-6.2-astra` | `high`           |
| Simulation programming and routine proof-assistant engineering | `gpt-6.2-sol`   | `high`           |
| Documentation, indexing, and checkpoint maintenance            | `gpt-6.2-sol`   | `medium`         |
| Final research synthesis and adjudication                      | `gpt-6.2-astra` | `xhigh`          |

Escalate a narrow, unresolved mathematical problem from `high` or `xhigh` to `max` when the expected value justifies the cost. Escalate proof-assistant engineering to Astra for difficult formalization problems. Do not treat more reasoning tokens, model prestige, or agreement between two models as a guarantee of correctness.

Both GPT-6.2 models support `low`, `medium`, `high`, `xhigh`, and `max`; do not set `none`. Check supported settings before changing model IDs. These recommendations are project-specific starting hypotheses, not measured performance claims.

## 2. Configure processing speed independently of effort

- Use Standard (`service_tier: "default"`) when latency is unimportant or the budget is tight.
- Use Fast (`service_tier: "fast"`; `"priority"` is an alias) for interactive research when the maintainer has authorized the higher spending. For the initial credit-funded exploration, Fast plus Astra `xhigh` is the suggested interactive profile.
- Use Ultrafast (`service_tier: "ultrafast"`) only when supported by the account, SDK/transport, and region, and explicitly authorized by the maintainer.
- Use Batch for eligible offline jobs when the delivery window fits the research schedule.
- Record the actual returned service tier. Do not silently upgrade to a more expensive tier or assume the requested tier was used.
- Treat speed as a latency choice, not a setting that increases reasoning effort or guarantees greater mathematical accuracy.

Example Responses API request body for an interactive discovery call (illustrative; supply the actual task, tools, and file context through the runner):

```json
{
  "model": "gpt-6.2-astra",
  "reasoning": { "effort": "xhigh" },
  "service_tier": "fast",
  "max_output_tokens": 100000,
  "input": "Continue the selected research cycle using AGENTS.md and the latest checkpoint."
}
```

Treat `max_output_tokens` as a ceiling, not a target. The ceiling includes internal reasoning and visible output; actual use depends on the task. Astra's documented maximum output is 128,000 tokens. For a proof-specific call, use `max` if budgeted; for a lower-cost run, change the tier to `default`.

Do not add unsupported sampling parameters such as `temperature` or `top_p` for GPT-6.2 Responses requests. Use the current SDK and Responses API documentation to configure tools and context. Do not assume this example enables filesystem, internet, Lean, Python, or multi-agent execution by itself.

## 3. Budget before dispatch

Use the following dated rates for illustrative planning. Recheck current pricing, account eligibility, context-length surcharges, caching, and tool fees before actual calls.

| Model / tier                          | Uncached input per 1M tokens | Output per 1M tokens |
| ------------------------------------- | ----------------------------:| --------------------:|
| Astra / Standard                      | $8                           | $40                  |
| Astra / Fast                          | $16                          | $80                  |
| Astra / Ultrafast (temporary 3× rate) | $24                          | $120                 |
| Sol / Standard                        | $2                           | $10                  |
| Sol / Fast                            | $4                           | $20                  |

The Astra model page documents a long-context surcharge when input exceeds 272,000 tokens: input/cache rates double and output rates increase by 1.5× for the entire request. It documents Ultrafast at 3× Standard through February 28, 2027, and 6× starting March 1, 2027 (Pacific time). Apply the actual current rates rather than treating these figures as permanent constants.

Estimate an uncached, short-context call as:

```text
estimated_cost = (input_tokens * input_rate + output_tokens * output_rate) / 1_000_000
```

Count reasoning tokens in billed output usage without double-counting them. Include cache reads/writes, tools, retries, and other billable items in actual accounting. The following example excludes those charges and assumes 50,000 uncached input tokens and 50,000 total output tokens per call:

| Astra tier      | Example cost per call |
| --------------- | ---------------------:|
| Standard        | $2.40                 |
| Fast            | $4.80                 |
| Ultrafast at 3× | $7.20                 |

Configure token limits per request based on the task and authorized budget; the illustrative calls use 50,000 output tokens, not a 100,000-token allowance. In particular, the sample API call's 100,000-token maximum can cost substantially more than a call using 50,000 output tokens.

- Obtain a run-level dollar budget and permitted tiers from the maintainer or trusted runtime configuration. Never infer spending authorization from available account credits or a public repository instruction.
- Set per-call and per-cycle limits in the orchestration layer. Account for concurrently running calls, tools, and retries; reserve estimated worst-case cost before dispatch.
- Stop launching new calls when the next call would exceed the remaining authorized allocation. If a hard cost guarantee cannot be implemented, report the limitation rather than claim it is enforced.
- Prefer short, dependency-targeted inputs. Keep stable instructions in the initial developer message for eligible caching; do not rely on caching to preserve research state.
- Save a checkpoint before exhausting the run budget. Never consume credits merely to consume credits.
- Keep actual account balances, API keys, billing identifiers, and other private data outside the public repository.

## 4. Run independent research passes

Use separate sessions, subagents, or model calls where supported. Apply the following roles within a bounded research cycle:

1. **Discovery** (Astra `xhigh`): construct a precise mathematical object, conjecture, or plausible obstruction. Deliver assumptions and a concrete question.
2. **Formalization** (Astra `max`): derive the strongest defensible result; provide explicit proof steps or mark remaining gaps.
3. **Adversarial review** (Astra `max`): attempt independent derivation and falsification. Examine quantifiers, degeneracies, hidden assumptions, and prior work. Record a verdict with evidence.
4. **Computational testing** (Astra `high`, Sol `high` for engineering): implement reproducible experiments, compare baselines, and test predictions or counterexamples. Keep observed data separate from proofs.
5. **Synthesis** (Astra `xhigh`, Sol `medium` for routine record updates): reconcile results and disagreements; update the authoritative ledger, dependencies, and checkpoint.

Allocate effort based on the research question rather than treating all five passes as mandatory for every small change. If a result fails review, retain the failure and revise or withdraw the proposition. For important claims, consider an independently configured model or formal verification tool, not just another prompt to the original session.

## 5. Integrate with the API runner

- Load the repository-root `AGENTS.md` as stable developer instructions at the start of a fresh session.
- Load the latest `CHECKPOINT.md` (or CP-001 in the founding ledger if a standalone checkpoint is not present), this routing reference, and only the task-relevant dependencies.
- Make repository read/write, numerical execution, literature retrieval, and proof checking available through explicitly configured tools with bounded permissions.
- Dispatch role-specific model calls using the table above. Make the host enforce cost and concurrency limits; do not assume a model can change its own model ID, reasoning effort, or service tier mid-response.
- Supply one bounded task per call, including success criteria and required output files. Use isolation for parallel changes; merge through a designated synthesis pass.
- Record a run manifest with cycle and role IDs, model, requested effort, requested and actual tier, API usage, estimated/actual cost if available, source commits, tool versions, execution status, and output artifact paths. Preserve verifiable proof and experiment artifacts rather than undocumented internal reasoning.
- Resume from repository state rather than treating conversation IDs, prompt caching, or provider-side retention as durable project memory.

Agent-aware environments may discover `AGENTS.md` automatically. A plain Responses API request does not automatically read your GitHub checkout or local files. The runner must explicitly supply instructions and expose the relevant tools or file contents.

## 6. Documentation sources

Recheck these official pages when changing model, API, or spending configurations:

- GPT-6.2 Astra: https://developers.openai.com/api/docs/models/gpt-6.2-astra
- Model catalog (model IDs and efforts): https://developers.openai.com/api/docs/models
- Pricing: https://developers.openai.com/api/docs/pricing
- Reasoning: https://developers.openai.com/api/docs/guides/reasoning
- GPT-6.2 integration guidance: https://developers.openai.com/api/docs/guides/latest-model
- Fast mode: https://developers.openai.com/api/docs/guides/fast-mode
- Ultrafast mode: https://developers.openai.com/api/docs/guides/ultrafast-mode
- Responses API request reference: https://developers.openai.com/api/reference/resources/responses/methods/create

Treat the maintained project research files as the authoritative source of mathematics, and the current provider documentation as authoritative for API capabilities and prices. Record discrepancies and unavailable settings before execution.
