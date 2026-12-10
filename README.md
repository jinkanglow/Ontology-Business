<div align="center">

# Ontology Business Map

**Turn business knowledge into structured, connected and explainable business models.**

![Version](https://img.shields.io/badge/version-4.0.0-blue)
![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Models](https://img.shields.io/badge/business_views-6-0F766E)
![Tests](https://img.shields.io/badge/regression_tests-46%2F46-brightgreen)
![Status](https://img.shields.io/badge/status-qualification_preview-orange)

[Overview](#overview) · [Quick start](#quick-start) · [Examples](#explore-the-examples) · [Architecture](#architecture) · [Quality](#quality-and-qualification)

</div>

---

## Overview

Ontology Business Map (OBM) is an AI-agent skill and Python toolchain for understanding, modeling and reviewing enterprise business domains.

Give an agent an industry, a business domain and, optionally, supporting documents. OBM guides it through business discovery, modeling decisions, structured JSON generation, validation and delivery of six connected YAML models and an offline interactive ontology graph.

The purpose is not simply to document software entities. It is to explain how a business works: who acts, what they commit to, which rules govern decisions, what actually happens, and how those facts affect operational and economic outcomes.

> **Business reality before technical representation. Modeling judgment before automation.**

## What you get

| Deliverable | What it explains |
| --- | --- |
| **M1 · Object model** | Business identities, attributes, relationships and boundaries |
| **M2 · Behavior model** | Actions, responsibilities, authority and outcomes |
| **M3 · Rule model** | Decisions, constraints, calculations and evidence requirements |
| **ME · Event model** | Business facts, producers and subscribers |
| **M4 · Scenario model** | Business collaboration, workflows and exceptions |
| **M7 · Report model** | Metrics, measurement grain, source lineage and decision purpose |
| **Offline HTML graph** | Interactive relationships and model details without a hosted service |
| **Quality and business review** | Structural errors, warnings, evidence gaps and qualification status |

## Why OBM?

A conventional process diagram may show that a transaction is closed. A business ontology should also explain whether the service was delivered, the customer accepted it, payment was settled and the remaining obligations were discharged.

OBM helps agents keep these distinctions explicit:

- **Identity:** distinguish original transactions from subsequent adjustments.
- **Responsibility:** separate execution, authority, economic burden and contractual obligation.
- **Economics:** distinguish cash, entitlement, cost, contribution and profit.
- **Time:** distinguish occurrence, recording, effective time and reporting cutoff.
- **Evidence:** preserve unknowns rather than inventing business facts.
- **Exceptions:** retain original history when modeling cancellation, reversal, compensation or recovery.

## Quick start

### 1. Set up the toolchain

Requires Python 3.8 or later and PyYAML. Download or clone the project, then open a terminal in its root directory.

```bash
python -m pip install -r requirements.txt
python scripts/obm.py --help
```

### 2. Give your AI agent a business problem

Open [SKILL.md](SKILL.md) in an agent that can read and write project files and execute Python commands. Follow the agent's own skill-loading procedure if it supports one.

Example request:

```text
Use ontology-business-map in BUILD mode.
Industry: E-hailing
Business domain: Driver settlement and refund reconciliation

Distinguish service completion, driver entitlement, platform fees,
refund responsibility, cash payments and reversals.
Use the supplied transaction records as evidence.
Preserve unknown contractual terms.
Deliver six YAML models, an offline graph and a quality report.
```

The Python CLI validates and transforms models; it does not independently generate business knowledge or call an LLM.

### 3. Choose a working mode

| Mode | Use it when you want to… |
| --- | --- |
| `DISCOVER` | Understand a domain and identify evidence gaps before modeling |
| `BUILD` | Create all six business views from a defined scope (default) |
| `AUDIT` | Review existing models without changing them |
| `EVOLVE` | Extend existing models while preserving historical IDs and meanings |

### 4. Run an existing example

The repository includes generated fixtures, so you can inspect the output before building your own model.

```bash
python scripts/obm.py status examples/ehailing-v40
python scripts/obm.py check examples/ehailing-v40 --json
python scripts/obm.py merge examples/ehailing-v40 --strict
python scripts/obm.py quality examples/ehailing-v40 --strict
python scripts/obm.py quality examples/ehailing-v40 --release
```

The final command is expected to fail for this diagnostic fixture: its recorded quality score is **72/100**, below the release threshold of 80. This is intentional transparency, not a successful release.

To regenerate diagnostic outputs from the structurally valid merge:

```bash
python scripts/obm.py toyaml examples/ehailing-v40
python scripts/obm.py render examples/ehailing-v40 --strict
python scripts/obm.py selftest examples/ehailing-v40
```

Open `examples/ehailing-v40/yaml/ontology-graph.html` in a local browser. GitHub's file preview is not an interactive HTML host; download the HTML to explore it.

## Architecture

```mermaid
flowchart TD
    A[Industry + domain + evidence] --> B[Business discovery]
    B --> C[Modeling judgment and knowledge routing]
    C --> D[Global ID skeleton]
    D --> E[Six JSON model fragments]
    E --> F[Fragment validation]
    F --> G[Merge and cross-model validation]
    G --> H[Quality and business review]
    H --> I{Release gate}
    I -->|Pass| J[Qualified engineering output]
    I -->|Fail| K[Targeted repair or diagnostic preview]
    K --> E
    J --> L[Six YAML models + offline graph + reports]
```

Diagnostic previews may also be exported from a structurally valid current merge, but must remain labeled as such.

The six views share a global ID skeleton. The closed-field schema defines permitted fields; JSON is the generation format, and `toyaml` is the sole YAML serialization path. Failed or stale merges cannot be exported through that command.

## Explore the examples

| Example | Business question | Files |
| --- | --- | --- |
| Procure-to-pay | How do ordered, received, accepted, invoiced and paid quantities reconcile? | [Model](examples/procure-to-pay-v29/) · [Review](examples/procure-to-pay-v29/business-review.md) |
| Manufacturing | Can production incentives diverge from actual shipments? | [Model](examples/manufacturing-v33/) · [Review](examples/manufacturing-v33/business-review.md) |
| Procurement decision | Does a lower unit price actually reduce period cost? | [Model](examples/procurement-decision-v34/) · [Review](examples/procurement-decision-v34/business-review.md) |
| E-hailing | How do refunds, payment reversals and replacement payments affect cash and responsibility? | [Model](examples/ehailing-v40/) · [Review](examples/ehailing-v40/business-review.md) |

These are synthetic, author-built examples, not verified enterprise implementations.

### Example: one balance, different business histories

The v4.0 E-hailing fixture illustrates why a current balance alone is insufficient.

| Transaction | Cash movement | Cumulative net cash |
| --- | ---: | ---: |
| Original payment P1 | +RM20 | RM20 |
| Cash reversal R1 | −RM4 | RM16 |
| Replacement payment P2 | +RM4 | RM20 |

The final cash position matches the original position, but the transaction history is different. OBM models the reversal separately and retains its relationship to the original payment. Final contractual entitlement and discharge remain unknown without the applicable evidence.

```mermaid
flowchart LR
    P[Original payment P1] --> R[Reversal R1]
    P --> N[Replacement payment P2]
    P --> Q[Net cash reconciliation]
    R --> Q
    N --> Q
    Q --> U[Discharge requires separate evidence]
```

[Object model](examples/ehailing-v40/yaml/m1-object-model.yaml) · [Report model](examples/ehailing-v40/yaml/m7-report-model.yaml) · [Offline graph](examples/ehailing-v40/yaml/ontology-graph.html) · [Quality report](examples/ehailing-v40/quality-report.json)

## Knowledge foundations

OBM routes relevant business reasoning guidance rather than loading every reference for every task.

| Foundation | Applied to |
| --- | --- |
| Enterprise Ontology | Commitments, transactions, responsibilities and discharge |
| Domain-Driven Design | Identity, aggregates, bounded contexts and domain language |
| Ontology Engineering & Knowledge Graphs | Semantic relationships, context, provenance and consistency |
| Decision Model | Decision inputs, dependencies, rules and unknowns |
| Business Process Management | Actual execution, handoffs, exceptions and recovery |
| Economic and organizational reasoning | Resource constraints, incentives, value capture and reconciliation |

Explore [references/](references/) for the detailed reasoning guides and [prompts/](prompts/) for the nine modeling stages.

## CLI reference

| Command | Purpose |
| --- | --- |
| `init` | Initialize a modeling workspace |
| `status` | Inspect workspace progress |
| `check` | Validate JSON fragments, fields, IDs and references |
| `merge` | Merge fragments and synchronize cross-model references |
| `quality` | Evaluate coverage, budgets, anti-patterns and supplied reviews |
| `toyaml` | Serialize the current valid merge into six YAML files |
| `render` | Generate the offline interactive graph |
| `selftest` | Run output smoke checks |
| `fromyaml` | Import existing YAML into model fragments |

For a new workspace:

```bash
python scripts/obm.py init my-model --industry "Retail" --domain "Order fulfillment"
```

Have the agent populate the skeleton and JSON fragments before running validation. See [SKILL.md](SKILL.md) for the complete workflow and `python scripts/obm.py COMMAND --help` for command options.

## Quality and qualification

OBM separates engineering validity from business truth.

| Qualification layer | Meaning |
| --- | --- |
| Structural validation | Fields, IDs, references and merge consistency |
| Engineering quality | Coverage, scope, report semantics and anti-pattern checks |
| Semantic assurance | Bounded arithmetic checks and supplied review evidence |
| Business qualification | Whether the model accurately represents actual business mechanisms |

The engineering release gate requires zero errors and an effective score of at least **80/100**. Scope adjustments are constrained and review declarations are digest-bound. Supplied invalid, stale or failed reviews block release. A passing score does not establish independent business certification.

### Current release status — v4.0

| Measure | Recorded result |
| --- | --- |
| Regression tests | 46/46 passed |
| Historical file paths retained | 395/395 |
| E-hailing fixture structural errors | 0 |
| E-hailing fixture quality | 72/100 — release blocked |
| Independent agent comparison | Not completed |
| Real enterprise validation | Not completed |

Run the regression suite:

```bash
python -m unittest discover -s tests -v
```

See the [v4.0 test record](tests/v4.0-results.txt) and [release notes](RELEASE-NOTES.md). The badge above reflects the recorded v4.0 regression run, not a live CI service.

<details>
<summary><strong>Current limitations</strong></summary>

- Cross-source report expressions are conceptual; no general query engine is provided.
- Bounded arithmetic execution does not verify contractual or accounting correctness.
- Temporal attributes exist, but general historical cutoff execution is not implemented.
- The v4.0 reversal object still lacks an associated behavior in the fixture.
- Offline graph smoke tests do not establish browser interaction correctness.
- Independent paired agent experiments and expert business review remain outstanding.

</details>

## Repository structure

```text
ontology-business-map/
├── SKILL.md          # Active agent instructions
├── README.md         # Project homepage
├── RELEASE-NOTES.md  # Version history and limitations
├── schema/           # Closed-field model contract
├── prompts/          # Nine modeling stages
├── references/       # Business reasoning guides
├── scripts/          # CLI, bounded execution and graph renderer
├── assets/           # Offline ECharts and Mermaid assets
├── examples/         # Generated models and diagnostic outputs
├── benchmarks/       # Synthetic challenges and reviewer keys
├── tests/            # Regression tests and recorded results
└── legacy/           # Historical contracts and skill instructions
```

## Roadmap

The next development phase prioritizes evidence-driven modeling refinement: independent baseline-versus-candidate experiments, cross-industry qualification, behavior completeness, temporal consistency and economic reconciliation. New automation should address observed, deterministically verifiable defects rather than replace business judgment.

## Contributing

When proposing an improvement, include a business evidence packet, the affected model IDs, a counterexample demonstrating the defect, the proposed repair and regression results. Preserve existing schema compatibility and historical meaning. Keep benchmark answer keys separate from generation inputs.

---

<div align="center">

**Understand the business. Model the mechanism. Verify the result.**

[Start with SKILL.md](SKILL.md) · [Browse examples](examples/) · [Read release notes](RELEASE-NOTES.md)

</div>
