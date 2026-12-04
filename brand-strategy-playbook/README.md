# Brand Strategy Playbook

**A practical reference for evidence-led branding, commercial strategy, creative differentiation and adaptive brand systems.**

Edition 1.0 · December 2026 · Industry-neutral · Markdown-first

This repository is a structured library of strategic methods, worksheets, research protocols and implementation tools. Its purpose is to move from market evidence to strategic decisions, then translate those decisions into brand expression, customer experience and measurable outcomes. It contains no client work or personal portfolio projects. Examples and sample data are fictional.

## Start here

| Resource | Purpose |
|---|---|
| [Framework library](frameworks/README.md) | 29 frameworks, including the 11 core methods and 18 complementary approaches |
| [2027 market outlook](research/2027-market-outlook.md) | Current demand signals, limitations and strategic priorities |
| [Competency map](competencies/README.md) | Ten professional capabilities and execution guides |
| [Learning roadmap](roadmap/2027.md) | Six-month curriculum and second-half application |
| [Execution workflow](playbooks/strategy-workflow.md) | End-to-end strategic engagement and decision gates |
| [Templates](templates/README.md) | Copy-ready briefs, research logs, audits and decision worksheets |
| [Worked example](examples/fictional-repair-network.md) | Integrated application with explicitly synthetic numbers |
| [Measurement toolkit](tools/README.md) | Python calculators, example CSVs and tests |
| [Glossary](glossary.md) | Key terminology and distinctions |
| [References](references.md) | Source register, attribution and evidence boundaries |
| [Framework index CSV](framework-index.csv) | Machine-readable catalogue |

## Strategic operating model

```mermaid
flowchart TD
    A[Business problem and baseline] --> B[Market and consumer intelligence]
    B --> C[Positioning and commercial choices]
    C --> D[Identity, semiotics and worldbuilding]
    D --> E[Creative and experience delivery]
    E --> F[Operational alignment and ecosystem impact]
    F --> G[Measure, learn and govern]
    G --> B
    G --> C
```

## Choose a method by decision

| Decision | Start with |
|---|---|
| Why do buyers choose or switch? | Laddering, Jobs to Be Done, COM-B, category entry points |
| Where should the brand compete? | Competitive positioning, challenger framework, Blue Ocean, value proposition |
| What should remain recognisable? | Identity prism, Aaker brand vision, distinctive assets, architecture |
| How should the brand express meaning? | Brand universe, cultural branding, semiotics, functional metaphors, counter-category |
| How does the organisation deliver the promise? | Brand compass, organisational metaphors, ecosystem and circular design |
| How should investment and change be governed? | Brand equity, marketing effectiveness, Three Horizons, adaptive playbook |
| How should AI discovery be evaluated? | GEO audit and brand intelligence |

## Principles

1. Begin with a decision, not a favourite framework.
2. Separate observed evidence, inference, hypothesis and recommendation.
3. Treat named conceptual models as lenses, not automatic predictors.
4. Test customer interpretation and actual behaviour before making claims.
5. Protect existing brand recognition; change should earn its cost.
6. Measure commercial contribution, not just engagement or impressions.
7. Use AI for assisted analysis and production, not invented evidence or unauthorised use of intellectual property.

## Repository use

Read the relevant competency and framework, copy the worksheet into your own working file, and attach source evidence and a decision log. The Python tools require Python 3.10+ and no external libraries. Run `python -m unittest discover -s tests -v` from the repository root.

This is an independent educational synthesis. It is not endorsed by the cited authors or institutions. It does not reproduce their proprietary workbooks. No open-source licence has been selected; choose a licence appropriate for your original material before inviting reuse. See [contribution guidance](CONTRIBUTING.md).
