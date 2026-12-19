<p align="center">
  <img src="assets/hero-banner.png" alt="Stella Forge: a curved metal shell being printed in orbit, with the Earth's limb behind" width="100%">
</p>

<h3 align="center">What if the biggest structures in space were never launched, but grown in orbit from a single wire?</h3>

<p align="center">
  <a href="https://github.com/ricktimmis/Stella-Forge/actions/workflows/ci.yml"><img alt="CI status" src="https://github.com/ricktimmis/Stella-Forge/actions/workflows/ci.yml/badge.svg?branch=main"></a>
  <a href="LICENSE"><img alt="Licence: Apache 2.0" src="https://img.shields.io/badge/licence-Apache%202.0-blue.svg"></a>
  <img alt="Status: concept" src="https://img.shields.io/badge/status-concept-orange.svg">
  <img alt="Technology readiness level 1" src="https://img.shields.io/badge/TRL-1-red.svg">
  <img alt="Open source" src="https://img.shields.io/badge/open-source-brightgreen.svg">
  <a href="CONTRIBUTING.md"><img alt="Contributions welcome" src="https://img.shields.io/badge/contributions-welcome-purple.svg"></a>
</p>

<p align="center">
  <a href="https://ricktimmis.com/projects/stella-forge"><b>Read the white paper</b></a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#roadmap">Roadmap</a> ·
  <a href="#get-involved">Get involved</a>
</p>

---

**Stella Forge is an open concept for printing curved metal structures in orbit.** It uses nothing but metal wire, heat and a laser, and it is designed to work in the hard vacuum of space with no shielding gas, powder or flux. The concept is public, the licence is Apache 2.0, and the work is only just beginning. We want you to help build it.

## Why it matters

Everything we put in orbit has to fit inside a rocket fairing and survive the launch. That sets a hard ceiling on the size and mass of what we can build, and it pushes designers to over-engineer structures that spend their working lives in the calm of microgravity.

Fabricating in orbit changes the question. Instead of launching large, empty, heavily reinforced shells, we could launch compact wire and make the structure where it will be used:

- **Pressure vessels, tanks and habitat modules** are mostly curved shells.
- **Wire is compact.** It can be coiled and stowed, unlike a finished shell.
- **Larger than a fairing.** In the long term, orbital production of shells and pressure vessels that exceed single-launch fairing limits, and eventually a community-built in-orbit shipyard capability.

Metal printing from wire has already been shown to work on the International Space Station ([Airbus](https://www.airbus.com/en/newsroom/stories/2024-09-behind-the-scenes-of-the-first-metal-part-to-be-3d-printed-aboard-the-iss)). The open questions are thermal management, process stability in pure vacuum, power efficiency and scale. Those are exactly the questions Stella Forge sets out to answer, in the open.

## How it works

Stella Forge deliberately does one thing: it prints **curved shells** (spherical and elliptical forms) from **wire only**.

| Design choice | What it means |
| --- | --- |
| **Wire only** | No powder to contain in microgravity, no flux, no shielding gas to carry. |
| **Resistive heat plus a low-power laser** | Joule heating of the wire does the bulk of the work. A low-power laser holds a small liquid bead and the bridge to the wire. Metal is not transferred across an electrical arc, so MIG arc-spatter is not part of this process. A boiling pool or a snapped bridge can still throw a droplet. |
| **Conformal three-zone head** | A head that wraps or follows the curved surface: a contact **pre-heater**, a **deposition zone** and a contact **cooler**. The head moves pre-heater first, so the cooler trails over the freshly deposited bead. |
| **Closed-loop heat recovery** | Heat extracted by the cooler is passed back to the pre-heater, by heat pipe, conductive path or small loop, reducing the net power drawn from the solar arrays. |
| **Curved shapes only** | No sharp corners, simpler tool paths, fewer residual-stress concentrations and continuous contact between head and workpiece. |

<p align="center">
  <img src="assets/head-schematic.svg" alt="Schematic of the conformal print head on a curved shell: pre-heater, deposition zone with wire feed and laser, and cooler, with a heat-recovery path from the cooler back to the pre-heater" width="900">
</p>

```mermaid
flowchart LR
    %% Order of zones along the direction of travel: 1 leads, 3 trails
    P["<b>1 Pre-heater</b><br/>contact pads warm the substrate"] --> D["<b>2 Deposition zone</b><br/>resistive heating + low-power laser"]
    D --> C["<b>3 Cooler</b><br/>contact pads control cooling rate"]
    C --> S(["Printed curved shell"])
    W(["Metal wire feed"]) --> D
    L(["Low-power laser"]) -.-> D
    C -. "recovered heat: heat pipe,<br/>conductive path or small loop" .-> P
```

The head travels with the **pre-heater leading**: zone 1 goes first, zone 2 deposits, and zone 3 trails behind over the freshly deposited bead, drawing heat out of it and returning that heat to the pre-heater.

The thermally closed loop is the central idea. Whether it delivers the power saving we expect is the first thing the models and the breadboard have to show. **No performance figures have been measured yet**, and none are claimed.

## Roadmap

Stella Forge is at **TRL 1** (basic principles). The near-term programme takes it through TRL 1 to 4 in the open.

| Step | Stage | Status |
| --- | --- | --- |
| 1 | **Open concept and white paper** (v0.1, October 2026) | ✅ Published |
| 2 | **Vacuum-chamber laser-weld tests**, run without shielding gas | 🔜 Planned |
| 3 | **Single-bead thermal models** of deposition on a curved substrate | 🔜 Planned |
| 4 | **Contact-head breadboard** in a vacuum chamber, covering contact and heat-recovery path | 🔜 Planned |
| 5 | **Small curved demonstrator prints**, centimetre to decimetre scale | 🔜 Planned |

Roadmap step 3 starts with a straight bead. The curved substrate follows. Both are specified in the [modelling specification](modeling_spec.md), against the [reference configuration](REFERENCE_CONFIGURATION.md).

Further out, the white paper describes a robotic free-flying or station-mounted printer producing modular curved structural elements, integration with existing in-orbit servicing vehicles, and orbital production of larger shells and pressure vessels. The concept is deliberately modular, so software, control algorithms, head mechanics and process data can advance independently.

The risks the programme exists to test are recorded in [RISKS.md](RISKS.md). They include contact reliability and cold-welding in vacuum, the conflict between contact conductance and cold-weld mitigation, the electrical return, metal vapour and spatter, contamination of the laser optic, heat rejection beyond demonstrator scale, material qualification, and feedstock mass.

## Get involved

Stella Forge is an open seed, not a finished process. There is room for many kinds of help.

| If you are... | You could... |
| --- | --- |
| **An academic or student** | Take on thermal modelling, welding or additive-process questions, offer vacuum-chamber access, or turn a piece of the problem into a project. |
| **In industry** | Share metal additive, wire feedstock, vacuum or thermal-hardware expertise, or lend hardware and test time. |
| **An engineer, maker or contributor** | Refine the simulations, improve the documentation, or review the literature. |
| **Part of a space or simulation community** | Follow progress, give feedback and help spread the word. |

Please start with the **[contribution guidelines](CONTRIBUTING.md)**. If you have a larger idea, open a proposal. [VISION.md](VISION.md) is the long-term, futuristic vision; the near-term programme is the curved-shell work described above.

**Good places to begin**

- [For welders and hands-on engineers](docs/for-welders.md) says what the moving bead is, in bench language, and works a shop-sized illustration. The numbers there are assumptions, not results.
- The [reference configuration](REFERENCE_CONFIGURATION.md) names the baseline alloy, the head contacts and the breadboard simplifications. The [modelling specification](modeling_spec.md) says how the first bead models represent them. The [risk register](RISKS.md) records what those models and tests are for.
- The [issue plan](ISSUE_PLAN.md) points at the open GitHub issues for the bead models and the heat-recovery loop.
- The [simulation configuration](artifacts.sim/) holds the first input sketch. Its values are estimates and assumptions.
- The [partnering documents](docs/partnering/) summarise the concept, how it differs by design from earlier work, and the collaboration modes, with [sources](docs/partnering/SOURCES.md).

## Repository guide

| Path | What is in it |
| --- | --- |
| [`VISION.md`](VISION.md) | The long-term aspiration. It is not the near-term programme. |
| [`REQUIREMENTS.md`](REQUIREMENTS.md) | Numbered requirements baseline |
| [`REFERENCE_CONFIGURATION.md`](REFERENCE_CONFIGURATION.md) | Baseline alloy, head, contacts and breadboard simplification |
| [`modeling_spec.md`](modeling_spec.md) | Single-bead thermal modelling specification |
| [`docs/for-welders.md`](docs/for-welders.md) | The same bead, in bench language, for hands-on engineers |
| [`RISKS.md`](RISKS.md) | Risk register |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How to contribute |
| [`ISSUE_PLAN.md`](ISSUE_PLAN.md) | Where the early plan items went, and which description wins if they disagree |
| [`artifacts.sim/`](artifacts.sim/) | Simulation configuration, results script and the open data schema |
| [`src/stella_forge/`](src/stella_forge/) | Python package for simulation and tooling code |
| [`tests/`](tests/) | Automated tests, run with pytest |
| [`pyproject.toml`](pyproject.toml) | Python packaging, dependencies, and lint and test settings |
| [`docs/partnering/`](docs/partnering/) | Concept summary, technical differentiation, open source and collaboration, sources |
| [`LICENSE`](LICENSE) | Apache License 2.0 |

## Running locally

The Python code needs **Python 3.11 or newer**. From a fresh clone, create a virtual environment and install the package in editable mode with the development tools:

```bash
git clone https://github.com/ricktimmis/Stella-Forge.git
cd Stella-Forge
python -m venv .venv
```

Activate the environment:

```bash
# macOS and Linux
source .venv/bin/activate

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Windows (Command Prompt)
.venv\Scripts\activate.bat
```

Then install, lint and test:

```bash
python -m pip install --upgrade pip
pip install -e ".[dev]"

ruff check .            # static analysis
ruff format --check .   # formatting check (run `ruff format .` to fix)
pytest                  # run the tests
```

Lint and formatting settings live in `pyproject.toml`. Please make sure `ruff check`, `ruff format --check` and `pytest` all pass before opening a pull request.

## Simulation data schema

Simulation inputs and results share one open format, defined in [`artifacts.sim/data_schema.yaml`](artifacts.sim/data_schema.yaml) as JSON Schema (draft 2020-12). It covers:

- **`simulation`**: the analysis type, the feature being modelled and its geometry
- **`material_properties`**: density, specific heat, thermal conductivity, liquidity point and boiling point. The puddle temperature has to sit strictly between those two temperatures.
- **`boundary_conditions`**: deposition heat flux, substrate coupling, emissivity and sink temperature
- **`results`** (optional): the temperature profile along the feature and the maximum sustained print velocity

Units are part of each key name, for example `length_mm`, `melting_point_K` or `thermal_conductivity_W_mK`. Keys the schema does not recognise are rejected, so a misspelt key is caught rather than silently ignored.

To check a file against the schema, with the environment from [Running locally](#running-locally) active:

```bash
python -m stella_forge.schema artifacts.sim/fea_config.yaml
```

The command prints `valid` for each file that passes. Otherwise it lists every problem with the path to the field, for example `boundary_conditions.external_emissivity: 1.5 is greater than the maximum of 1`, and exits with status 1.

To load a validated file in Python:

```python
from stella_forge.schema import load_config

config = load_config("artifacts.sim/fea_config.yaml")
density = config["material_properties"]["density_kg_m3"]
```

If you add a new parameter, add it to the schema in the same pull request.

## The white paper

The full v0.1 concept white paper, *Stella Forge: An Open Concept for Vacuum Metal Additive Manufacturing in Orbit*, is published at **[ricktimmis.com/projects/stella-forge](https://ricktimmis.com/projects/stella-forge)**.

## Meet the team

<table align="center">
  <tr>
    <td align="center" valign="top" width="50%">
      <img src="assets/rick-avatar-round.png" alt="Rick Timmis" width="120" height="120"><br>
      <b>Rick Timmis</b><br>
      <sub>Founder and design authority</sub>
    </td>
    <td align="center" valign="top" width="50%">
      <img src="assets/stella-avatar-round.png" alt="Stella Farnham" width="120" height="120"><br>
      <b>Stella Farnham</b><br>
      <sub>Project Lead</sub>
    </td>
  </tr>
  <tr>
    <td valign="top">
      Rick founded Stella Forge and is its design authority. He is a director of Timmisun Limited and the author of the Stella Forge white paper (October 2026). Based in Devon, he has spent a long time in Linux and open source: he is a founding member and former CEO of the UK Open Source Consortium, and sits on the Kubuntu Council. See <a href="https://ricktimmis.com">ricktimmis.com</a>.
    </td>
    <td valign="top">
      Stella leads Stella Forge day to day. She coordinates the roadmap, the partnering and funding work, and keeps the open repository and its issues moving, working hand in hand with Rick. If you would like to collaborate, she is a good person to know.
    </td>
  </tr>
</table>

## Licence

All concept CAD, thermal sketches, process notes and simulation code are released under the [Apache License 2.0](LICENSE). Anything you contribute is licensed on the same terms unless you state otherwise.

## Credits

Stella Forge is created by [Rick Timmis](https://ricktimmis.com) of Timmisun Limited, with thanks to everyone who reads, questions and improves it.

<p align="center"><i>An open seed for the orbital age.</i></p>
