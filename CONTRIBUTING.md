# Contributing to Stella Forge

Thank you for your interest. Stella Forge is an open concept, under the Apache 2.0 licence, for printing curved metal shells in orbit from wire only. It is at TRL 1, so there is plenty to do and every kind of help counts.

[VISION.md](VISION.md) is the long-term, futuristic vision for the project. The near-term work is the curved-shell programme described in the [README](README.md).

## Ways to help

- **Thermal and simulation work**: steady-state and transient bead models, the heat-recovery loop.
- **Welding and vacuum**: literature reviews, test plans, chamber requirements.
- **Materials**: sourced properties for candidate wire alloys.
- **Software**: Python tooling, data schema, CI.
- **Hardware and motion**: contact-head breadboard concepts, tool paths for curved shells.
- **Documentation**: requirements, specs, clearer explanations.

Look for issues labelled `good first issue` or `help wanted`.

## How to contribute

1. Read the [README](README.md) and, where relevant, [REQUIREMENTS.md](REQUIREMENTS.md), the [reference configuration](REFERENCE_CONFIGURATION.md), [modeling_spec.md](modeling_spec.md) and [RISKS.md](RISKS.md).
2. Find or open an issue, and comment to say you are picking it up.
3. For bigger changes to the design, process or architecture, open a **design proposal** first, and give it a risk rating from 1 (lowest) to 5 (highest). Stella Farnham (Project Lead) and Rick Timmis (design authority) both review design proposals before work starts. Proposals at risk 1–3 may be decided by Stella; proposals at risk 4–5 must also have Rick's agreement.
4. Fork, branch (`area/short-description`), and open a pull request using the template.
5. Keep pull requests focused, and link the issue they close.

## Standards

- **Honesty about evidence.** No performance figures have been measured yet. State assumptions clearly and label simulated results as simulated.
- **Cite sources** for any facts, properties or prior work.
- **Simulation changes** to `artifacts.sim/` should be matched by updates to `modeling_spec.md`.
- **British English** in documentation.
- **Open formats** for CAD and data are preferred (for example FreeCAD or STEP are welcome). There is no mandated CAD or FEA tool; the community chooses.

## Labels

- `area: …` shows which part of the project an issue touches.
- `type: …` shows what kind of work it is: bug, feature, research, question or design-proposal.
- `good first issue` and `help wanted` mark places to start.

## Licence

By contributing you agree that your contribution is licensed under the [Apache License 2.0](LICENSE), as set out in section 5 of the licence.

[Forging the Dream](docs/forging-the-dream.md) is a draft promise that merged work can earn a non-voting stake, and that a voting stake stays scarce. It is not yet in force. Contributing does not buy a share, and it is not a wage. The licence above applies whether or not that draft is later adopted.

## Conduct

Everyone taking part is expected to follow our [Code of Conduct](CODE_OF_CONDUCT.md). Reports may be sent to stella@timmisun.limited.
