# Requirements

## Purpose

This document is the first requirements baseline for Stella Forge. It turns the published concept into numbered, checkable statements, so that contributors can see what the concept is meant to do, where each statement comes from, and how it could be verified.

## Status

**Everything here is at concept stage (TRL 1) and unverified.** No performance figures have been measured. The requirements describe the intended concept as set out in the v0.1 white paper and the repository. They are not evidence that the concept works. Where a value is needed but does not exist yet, it is written as **TBD (to be set by thermal models / breadboard)** or as TBD with a note on who will set it. Nothing in this file should be quoted as a result.

## How requirement IDs work

- An ID has the form `REQ-<GROUP>-<NNN>`, for example `REQ-HEAD-003`.
- IDs are permanent. If a requirement is withdrawn, its entry stays with the status "Withdrawn", and its number is never reused.
- Each requirement has a **statement** (using "shall"), a **rationale**, a **source**, a **basis**, a **status** and a **verification intent**.
- **Basis** is *Stated* when the source says it directly, and *Derived* when the drafter has inferred it from the sources or from the repository plan. Derived requirements need particular attention at review.
- **Verification intent** is the kind of evidence expected: analysis (models and calculation), test (simulation runs or breadboard and laboratory work), or inspection (review of design, documents or files). It is an intention, not a plan.
- Source tags: **[WP §n]** is the v0.1 white paper (see [docs/partnering/SOURCES.md](docs/partnering/SOURCES.md)). Other tags name repository files or GitHub issues.

| Group | Meaning |
| --- | --- |
| `REQ-PRC` | Process (9) |
| `REQ-ENV` | Environment (3) |
| `REQ-GEO` | Geometry and scale (5) |
| `REQ-HEAD` | Print head (9) |
| `REQ-THM` | Thermal (6) |
| `REQ-SCI` | Science and simulation (10) |
| `REQ-OSS` | Open source and modularity (4) |
| `REQ-CMR` | Commercial and positioning (5) |

There are 51 requirements in this baseline.

## How to propose a change

1. Open an issue. Use the *design proposal* form for anything that changes a requirement, and give it a risk rating from 1 (lowest) to 5 (highest), as described in [CONTRIBUTING.md](CONTRIBUTING.md).
2. Say which requirement IDs are affected, what should change, and why. Cite sources.
3. Stella Farnham (Project Lead) and Rick Timmis (design authority) both review. Proposals at risk 1 to 3 may be decided by Stella. Proposals at risk 4 or 5 also need Rick's agreement.
4. Changes are made through a pull request that links the issue. Rick, as design authority, approves changes to this file.

## What is not claimed

- No efficiency, power, deposition-rate, scale or material-property figures. The white paper gives none, and none have been measured.
- No claim that the heat-recovery loop saves any particular fraction of power. That is the first thing the thermal models and breadboard have to show (REQ-THM-002). The loop is a recuperator between the fresh bead and the substrate ahead. It is not a source of the energy that heats and melts the wire (REQ-THM-006).
- No claim that the process is stable in vacuum, that cold-welding can be mitigated, or that vapour and spatter can be managed. These are the project's open risks [WP §6], kept in [RISKS.md](RISKS.md). Arc-transfer spatter, of the kind made by carrying metal across a MIG plasma, is absent by design (REQ-PRC-009). That is not a claim that a boiling pool or a snapped bridge throws no metal.
- No claim that one contact design can both maximise thermal conductance and avoid cold-welding. That pair is an open design problem (REQ-HEAD-009, RSK-002).
- No claim that the material is qualified for structural use.
- No claim of novelty or freedom to operate against patents.
- The values in `artifacts.sim/fea_config.yaml` are estimates and assumptions. They are not requirements, and they are not measured.
- This baseline covers the near-term curved-shell programme only. The long-term vision in [VISION.md](VISION.md) is not turned into requirements here.

## REQ-PRC: Process

What the deposition process is and must not rely on.

### REQ-PRC-001 Wire-only feedstock

- **Statement:** The process shall use metal wire as its only feedstock, with no powder, no flux and no shielding gas.
- **Rationale:** Powder is hard to contain in microgravity, and flux and gas must be carried and managed. Wire can be coiled and stowed.
- **Source:** [WP §2 Process Architecture]; [README, How it works]; [partnering/02 §2.1]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (design review of the feed path); Test (breadboard runs use wire only).

### REQ-PRC-002 Resistive heating as the bulk energy input

- **Statement:** The process shall heat the wire by resistive (Joule) heating, and this shall be the principal energy input to the deposit.
- **Rationale:** Putting most of the heat in through the wire itself aims to keep the power demand low in a power-limited orbital environment. The size of the share is not known yet.
- **Source:** [WP §2 Process Architecture]; [README, How it works] ("does the bulk of the work")
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis (energy balance in the thermal models); Test (measured power split on the breadboard). Share of total input: TBD (to be set by thermal models / breadboard).

### REQ-PRC-003 Low-power laser for melt-pool control

- **Statement:** The process shall use a low-power laser to control the melt pool and to keep the liquid bridge between wire and workpiece stable.
- **Rationale:** The laser is for control, not bulk melting. It holds the liquid bridge so the wire can join the bead without crossing an electrical arc (REQ-PRC-009). What counts as "low power" is not defined in the white paper.
- **Source:** [WP §2 Process Architecture]; [partnering/02 §2.1]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis; Test (breadboard). Laser power range: TBD (to be set by thermal models / breadboard).

### REQ-PRC-004 Stable liquid bridge

- **Statement:** The deposition zone shall maintain a stable liquid bridge from the wire to the workpiece during deposition.
- **Rationale:** A stable bridge is the stated purpose of the combined resistive and laser energy source in the deposition zone.
- **Source:** [WP §2 Print Head]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Test (breadboard observation in vacuum); Analysis (melt-pool and bridge models). Stability criterion: TBD (to be set by thermal models / breadboard).

### REQ-PRC-005 Peak temperature limit

- **Statement:** The process shall keep peak temperatures below the regimes that produce significant metal vapour or spatter.
- **Rationale:** Vacuum removes oxidation but raises evaporation rates, so the process window has to stay clear of significant vapour and spatter. The model expresses the liquid bead as a temperature window: above the liquidity point (`melting_point_K`) and below the boiling point (`boiling_point_K`). The boiling point is an upper bound, not a target. In hard vacuum, unacceptable evaporation can begin below it, and that tighter limit is still TBD.
- **Source:** [WP §2 Process Physics Notes]; [WP §6]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis (thermal models report peak puddle temperature against `melting_point_K` and `boiling_point_K`); Test (breadboard). Vacuum vapour-limit temperature inside that window, per alloy: TBD (to be set by thermal models / breadboard).

### REQ-PRC-006 Defined process window

- **Statement:** The project shall define, for each candidate wire alloy, a process window within which the process meets REQ-PRC-004 and REQ-PRC-005.
- **Rationale:** The white paper lists "process windows" among the early-stage work, but does not define any.
- **Source:** [WP §5]; [WP §7]
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis; Test. Window parameters and limits: TBD (to be set by thermal models / breadboard).

### REQ-PRC-007 Electrical feed and return

- **Statement:** The process shall deliver current into the wire through a contact tip, and shall return that current through a contact on the workpiece that is separate from the thermal pads.
- **Rationale:** Resistive heating needs a closed circuit. A sliding return in vacuum can arc. The material that conducts heat well at a pad is not assumed to be the material that should carry the current.
- **Source:** Derived from REQ-PRC-002; [REFERENCE_CONFIGURATION.md](REFERENCE_CONFIGURATION.md)
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (the return is drawn separately from the pads); Test (the return carries current in vacuum). Current and contact design: TBD.

### REQ-PRC-008 Laser optic in the presence of vapour

- **Statement:** The design shall keep metal vapour from depositing on the laser optic to the point that melt-pool control (REQ-PRC-003) is lost.
- **Rationale:** The laser is the control source. Hard vacuum does not blow the plume away, and vapour can condense on a window. The white paper names vapour and spatter as a risk and does not name the optic. This requirement records that inference.
- **Source:** Derived from REQ-PRC-003 and REQ-PRC-005; [WP §6]; [REFERENCE_CONFIGURATION.md](REFERENCE_CONFIGURATION.md)
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Test (witness window or optic transmission after a vacuum bead). Protection method and allowed transmission loss: TBD.

### REQ-PRC-009 No arc transfer of metal

- **Statement:** The process shall join the wire to the workpiece through a laser-held liquid bridge, and shall not transfer metal across an electrical plasma arc.
- **Rationale:** Spatter in MIG and MAG is produced by carrying molten metal across an arc: short-circuit re-strike, globular detachment, arc pressure and electromagnetic pinch. Those mechanisms are absent if the deposition zone has no arc column. Droplets from vapour recoil, or from a bridge that snaps, are different mechanisms and remain open (REQ-PRC-004, REQ-PRC-005). A fault arc at a broken electrical return is also different (REQ-PRC-007).
- **Source:** Derived from REQ-PRC-002 and REQ-PRC-003; [docs/for-welders.md](docs/for-welders.md)
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (no arc column in the deposition zone); Test (observation of the bridge in vacuum). This is not a claim that ejected metal is zero.

## REQ-ENV: Environment

The conditions the concept has to work in.

### REQ-ENV-001 Hard vacuum

- **Statement:** The process and the head shall operate in hard vacuum, with no reliance on gas for any function, including shielding and heat transfer.
- **Rationale:** The concept is intended for orbit. Conduction through contact pads takes the place of the convection that vacuum lacks.
- **Source:** [WP §2 Process Architecture]; [README]; [partnering/02 §2.1]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (design review for any gas dependency); Test (vacuum-chamber breadboard). Chamber pressure: TBD (see GitHub issue #14).

### REQ-ENV-002 Microgravity

- **Statement:** The design shall not depend on gravity for seating, settling or buoyancy-driven flow.
- **Rationale:** Microgravity gives no seating force and changes melt-pool shape, with more spherical free surfaces and less buoyancy-driven flow. Ground tests will not reproduce this fully.
- **Source:** [WP §2 Print Head]; [WP §2 Process Physics Notes]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis (models run without buoyancy terms); Inspection (design review). How far ground tests can represent microgravity: TBD (open question).

### REQ-ENV-003 Power-limited environment

- **Statement:** The head's net power demand shall be quantified in every thermal analysis, so that it can be compared with what a solar-array-powered platform could supply.
- **Rationale:** The concept is aimed at a power-constrained orbital environment. No power figure exists yet, and none is claimed.
- **Source:** [WP Executive Summary]; [partnering/02 §2.1]
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis. Available power: TBD (depends on the host platform, which is not yet defined).

## REQ-GEO: Geometry and scale

What the concept prints, and at what size.

### REQ-GEO-001 Spherical and elliptical forms only

- **Statement:** The concept shall target spherical and elliptical shell forms only. Other geometries are out of scope for the current baseline.
- **Rationale:** Restricting the geometry removes sharp corners, simplifies tool paths, reduces residual-stress concentrations and allows continuous conformal contact with the head. Pressure vessels, habitat modules and tanks fit this family.
- **Source:** [WP §2 Process Architecture]; [README, How it works]; [partnering/02 §2.1]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (scope check on proposals and models).

### REQ-GEO-002 No sharp corners

- **Statement:** Part geometry within the scope of REQ-GEO-001 shall have no sharp corners, with a smooth surface that the head can follow.
- **Rationale:** Sharp corners are what the geometry restriction is intended to avoid, and they would break continuous contact.
- **Source:** [WP §2 Process Architecture]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (design review); Analysis (tool-path curvature checks). Minimum radius of curvature: TBD (to be set by head design and tool-path work).

### REQ-GEO-003 Continuous conformal contact

- **Statement:** The head shall keep continuous contact with the workpiece surface during deposition.
- **Rationale:** The thermal closed loop depends on contact pads that conduct heat into and out of the substrate. Contact is only practical on the curved-shell family.
- **Source:** [WP §2 Process Architecture]; [partnering/02 §2.1]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Test (breadboard, contact monitoring); Analysis (contact mechanics). Contact quality metric: TBD.

### REQ-GEO-004 Tool paths for curved shells

- **Statement:** The project shall provide a tool-path approach for spherical and elliptical shells that respects the head's conformal contact constraints.
- **Rationale:** The geometry restriction is meant to simplify tool paths. That claim needs to be shown rather than assumed.
- **Source:** [WP §2 Process Architecture]; GitHub issue #16
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis (prototype path generator with plots). Shell sizes covered: TBD.

### REQ-GEO-005 Near-term demonstrator scale

- **Statement:** Near-term demonstrator prints shall be at centimetre to decimetre scale.
- **Rationale:** The near-term programme (TRL 1 to 4) is limited to small curved demonstrators. Larger structures are long-term vision only.
- **Source:** [WP §3 Near term]; [README, Roadmap step 5]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (demonstrator definition, GitHub issue #17). Specific dimensions: TBD.

## REQ-HEAD: Print head

The conformal three-zone head.

### REQ-HEAD-001 Conformal head

- **Statement:** The print head shall wrap, or closely follow, the curved surface of the workpiece.
- **Rationale:** A conformal head gives continuous contact for heating and cooling on a curved shell.
- **Source:** [WP §2 Print Head]; [README, How it works]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (design review); Test (breadboard).

### REQ-HEAD-002 Three sequential zones

- **Statement:** The head shall contain three zones in sequence: a contact pre-heater, a deposition zone and a contact cooler. The head shall travel pre-heater first, so that the cooler trails over the fresh bead.
- **Rationale:** The sequence preheats the substrate, deposits the bead, then controls how the bead cools.
- **Source:** [WP §2 Print Head]; [README, How it works]; [partnering/02 §2.1]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (design review); Test (breadboard).

### REQ-HEAD-003 Pre-heater

- **Statement:** The pre-heater shall raise the local substrate temperature by conduction, using contact pads.
- **Rationale:** Pre-heating the substrate ahead of the deposition zone is the pre-heater's stated function. Contact conduction is used because vacuum has no convection.
- **Source:** [WP §2 Print Head]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis; Test (breadboard). Target temperature rise: TBD (to be set by thermal models / breadboard).

### REQ-HEAD-004 Cooler

- **Statement:** The cooler shall extract heat from the fresh bead by conduction, using contact pads, to control the cooling rate and so the microstructure.
- **Rationale:** Cooling rate affects microstructure. The cooler is also the heat source for the recovery loop (REQ-THM-001).
- **Source:** [WP §2 Print Head]; [partnering/02 §2.1]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis; Test (breadboard). Cooling-rate target: TBD.

### REQ-HEAD-005 Contact force management

- **Statement:** The head shall manage contact force actively or compliantly.
- **Rationale:** Microgravity provides no seating force, so the head cannot rely on weight to keep its pads in contact.
- **Source:** [WP §2 Print Head]; [partnering/02 §2.1]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Test (breadboard); Analysis (contact mechanics). Contact force range: TBD.

### REQ-HEAD-006 Surface cleanliness

- **Statement:** The design shall control surface cleanliness at the contact interfaces between head and workpiece.
- **Rationale:** The white paper states that surface cleanliness is a design requirement. Clean contact is also linked to the cold-welding risk (REQ-HEAD-007).
- **Source:** [WP §2 Print Head]; [WP §6]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection; Test (breadboard). Cleanliness criterion and method: TBD.

### REQ-HEAD-007 Cold-welding mitigation

- **Statement:** The design shall include mitigation of cold-welding between the head's contact surfaces and the workpiece, including under continuous motion in vacuum.
- **Rationale:** The white paper states that cold-welding mitigation is a design requirement, and lists contact reliability and cold-welding under continuous motion in vacuum as a risk.
- **Source:** [WP §2 Print Head]; [WP §6]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Test (breadboard in vacuum, over repeated contact and motion); Analysis. Mitigation approach and acceptance criterion: TBD.

### REQ-HEAD-008 Vapour and spatter management

- **Statement:** The design shall manage metal vapour and residual spatter so that they do not compromise contact reliability (REQ-HEAD-006 and REQ-HEAD-007).
- **Rationale:** Vapour and spatter are listed as a risk. The link to the contact surfaces is the drafter's inference from the head design, so it is for review. Protection of the laser optic is a separate requirement (REQ-PRC-008).
- **Source:** [WP §6]; [WP §2 Process Physics Notes]
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Test (breadboard, inspection of contact surfaces after runs); Analysis. Acceptance criterion: TBD.

### REQ-HEAD-009 Conductance and cold-welding designed together

- **Statement:** The project shall treat thermal contact conductance and cold-welding mitigation as one design problem. A change that reduces conductance shall be reported against the heat the pad must carry, and a change that raises conductance shall be reported against the cold-weld risk.
- **Rationale:** High conductance in vacuum wants clean metal and contact pressure. Those are also the conditions for cold-welding. A coating that prevents welding adds thermal resistance. Writing the two requirements separately would allow a design to satisfy one and silently fail the other.
- **Source:** Derived from REQ-HEAD-006, REQ-HEAD-007 and REQ-THM-003; [REFERENCE_CONFIGURATION.md](REFERENCE_CONFIGURATION.md); RSK-002
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis; Test (breadboard reports heat flow and surface damage together). Pad material, coating and contact pressure: TBD.

## REQ-THM: Thermal

The closed-loop heat path and its limits.

### REQ-THM-001 Closed-loop heat recovery

- **Statement:** Heat extracted by the cooler shall be transferred back to the pre-heater by a heat pipe, a conductive path or a small loop. The choice between these shall be made by trade study.
- **Rationale:** Recycling heat is the central idea of the concept. It is intended to reduce the net power drawn from the solar arrays.
- **Source:** [WP Executive Summary]; [WP §2 Print Head]; [partnering/02 §2.1]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis (lumped-parameter model of the three options, GitHub issue #8); Test (breadboard of the heat-recovery path).

### REQ-THM-002 Net power benefit shown, not assumed

- **Statement:** The project shall quantify the net power demand with heat recovery against a no-recovery baseline, and shall not state a saving until it has been shown by analysis and breadboard test.
- **Rationale:** Whether the loop saves power is the first thing the models and breadboard have to show. No fraction of power saved is claimed.
- **Source:** [WP §7]; [partnering/02 §2.3]; GitHub issue #8
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis; Test. Efficiency and power figures: TBD (to be set by thermal models / breadboard).

### REQ-THM-003 Compensation for lack of convection

- **Statement:** Contact thermal control shall compensate for the absence of convection in vacuum.
- **Rationale:** In vacuum, heat moves by conduction and radiation only, so the contact pads carry the thermal control.
- **Source:** [WP §2 Process Physics Notes]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis; Test (breadboard). Required heat transfer rates: TBD.

### REQ-THM-004 Heat rejection

- **Statement:** The project shall assess the heat-rejection capacity of the cooler-to-radiator path for the demonstrator scale and for larger scales.
- **Rationale:** Heat-rejection capacity at larger scales is a listed risk. The sink conditions in artifacts.sim/fea_config.yaml are estimates only.
- **Source:** [WP §6]; artifacts.sim/fea_config.yaml
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis (radiative sink in thermal models). Rejection capacity: TBD.

### REQ-THM-005 Transient behaviour between passes

- **Statement:** The project shall model the transition from deposition to un-clamped travel, and establish the thermal buffer time needed between successive prints, with stated assumptions.
- **Rationale:** The head moves between phases, and the thermal shock and time lag of the contact pads affect what can be printed next. Un-clamping between passes is the breadboard simplification in the reference configuration. The flight head (REQ-GEO-003, REQ-HEAD-002) stays in contact and travels. A model shall say which of the two it represents.
- **Source:** [ISSUE_PLAN.md](ISSUE_PLAN.md) (deposition-to-travel transient); GitHub issue #7
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis (transient model). Buffer time: TBD (to be set by thermal models / breadboard).

### REQ-THM-006 Recuperator accounting

- **Statement:** Analyses of the heat-recovery loop shall treat it as a recuperator that moves heat from the hotter fresh bead to the cooler substrate ahead. They shall report recovered power against preheat level, and they shall keep the energy required to heat and melt the wire as a separate account that the loop does not supply.
- **Rationale:** A passive heat path runs from hot to cold, which is the direction from the cooler to the pre-heater. The difference shrinks as the substrate is preheated, so a single efficiency hides the result. Counting recovered heat as melt energy would overstate the power saving.
- **Source:** Derived from REQ-THM-001 and REQ-THM-002; [REFERENCE_CONFIGURATION.md](REFERENCE_CONFIGURATION.md)
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis (issue #8). Recovered power and melt power: TBD. No fraction is claimed.

## REQ-SCI: Science and simulation

How the concept is examined and what evidence is kept.

### REQ-SCI-001 Single-bead thermal models

- **Statement:** The project shall produce thermal models of a single bead on a curved substrate, covering steady-state and transient cases.
- **Rationale:** Detailed thermal models of a single bead are the first of the technical next steps in the white paper, and roadmap step 3. The modelling specification runs a straight bead first, because curvature is a small correction at centimetre scale, and then the curved substrate this requirement names.
- **Source:** [WP §7]; [README, Roadmap step 3]; GitHub issues #6 and #7
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis (reproducible script and documented assumptions). Results to be labelled as simulated.

### REQ-SCI-002 Documented and tested hypotheses

- **Statement:** The scientific hypotheses behind the fabrication method shall be written down, each with its assumptions. Each shall be examined by simulation, and later by breadboard test, and results shall be labelled as simulated or measured.
- **Rationale:** This restores the intent of the REQ-SCI-002 that earlier versions of the guidelines cited, in a form that fits the concept stage. Simulation alone does not validate physical behaviour, so experimental confirmation is a separate step (REQ-SCI-007).
- **Source:** Earlier CONTRIBUTION_GUIDELINES.md and REQUIREMENTS.md (git history); [CONTRIBUTING.md, Standards]; [partnering/02 §2.1] (each difference is a hypothesis to test)
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (review of the hypothesis list and of how results are labelled); Analysis.

### REQ-SCI-003 Parameter provenance

- **Statement:** Every model parameter shall be labelled as sourced (with citation), estimated or assumed. Sourced properties shall be cited.
- **Rationale:** The values in artifacts.sim/fea_config.yaml are estimates or assumptions. They must not be mistaken for measured values.
- **Source:** [CONTRIBUTING.md, Standards]; artifacts.sim/fea_config.yaml; GitHub issue #9
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (review of configuration files and the modelling specification).

### REQ-SCI-004 Candidate wire alloys

- **Statement:** The project shall review and cite material properties for candidate wire alloys, including temperature dependence where available.
- **Rationale:** Material properties drive the models. The current set is an estimate for chromium steel. Material qualification for structural use is an open risk, so no structural suitability is claimed.
- **Source:** [WP §6]; GitHub issue #9; artifacts.sim/fea_config.yaml
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis (literature review). Candidate alloys: TBD (open to community proposals).

### REQ-SCI-005 Sensitivity of assumptions

- **Statement:** The project shall report which boundary-condition assumptions dominate the model results.
- **Rationale:** The deposition flux, coupling coefficient, emissivity and sink temperature are all assumed values.
- **Source:** artifacts.sim/fea_config.yaml; GitHub issue #10
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis (sensitivity study).

### REQ-SCI-006 Vacuum test plan without shielding gas

- **Statement:** The project shall produce a test plan for wire-fed deposition in vacuum without shielding gas, covering objectives, samples and measurements, and have it reviewed by the design authority before tests start.
- **Rationale:** Vacuum laser-weld tests without shielding gas are roadmap step 2, and the test plan precedes any breadboard work.
- **Source:** [README, Roadmap step 2]; GitHub issue #12
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (design authority review). Test matrix: TBD.

### REQ-SCI-007 Breadboard of the contact head

- **Statement:** The project shall build and test a vacuum-chamber breadboard of the contact head and the heat-recovery path.
- **Rationale:** The breadboard is how the hypotheses behind REQ-HEAD-001 to REQ-HEAD-007 and REQ-THM-001 get tested.
- **Source:** [WP §3 Near term]; [WP §7]; [README, Roadmap step 4]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Test. Chamber and instrumentation needs: TBD (see GitHub issue #14).

### REQ-SCI-008 Demonstrator characterisation

- **Statement:** Small curved demonstrator prints shall be characterised, and the plan for what is measured shall be agreed before printing.
- **Rationale:** Candidate measurements named in the issue are geometry, porosity and strength. They are to be confirmed, not fixed.
- **Source:** [README, Roadmap step 5]; GitHub issue #17
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Test; Inspection (design authority review of the plan). Measurements and thresholds: TBD.

### REQ-SCI-009 Feedstock logistics

- **Statement:** The project shall assess feedstock mass logistics before any claim is made for anything beyond small demonstrators.
- **Rationale:** Feedstock mass logistics is a listed risk for larger structures. The white paper treats it as an experimental question.
- **Source:** [WP §3 Medium term]; [WP §6]
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Analysis. Mass and launch assumptions: TBD.

### REQ-SCI-010 Single reference configuration

- **Statement:** The project shall keep one reference configuration that names the baseline alloy, the head contacts, the energy inputs and the breadboard simplifications used for the first models and tests. A model, test or proposal shall say whether it follows that configuration or how it departs from it.
- **Rationale:** Without one configuration, a straight coupon with copper clamps and a traveling three-zone head are easy to model as if they were the same machine.
- **Source:** [REFERENCE_CONFIGURATION.md](REFERENCE_CONFIGURATION.md); [modeling_spec.md](modeling_spec.md)
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (review of model and test descriptions against the reference configuration).

## REQ-OSS: Open source and modularity

How the project is built and shared.

### REQ-OSS-001 Apache 2.0 licensing

- **Statement:** All concept CAD, thermal sketches, process notes and simulation code shall be released under the Apache Licence 2.0 on GitHub.
- **Rationale:** Open release lets engineers, students and hobbyists contribute, and shows prior thought for funders and collaborators.
- **Source:** [WP §4]; [WP §5]; LICENSE; [CONTRIBUTING.md, Licence]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (licence headers, LICENSE file, contributor agreement in the PR template).

### REQ-OSS-002 Open formats and no mandated tools

- **Statement:** The project shall prefer open formats for CAD and data, and shall not mandate a particular CAD or FEA tool. The community chooses.
- **Rationale:** This keeps the project open to contributors whatever tools they use. FreeCAD and STEP are welcome.
- **Source:** [CONTRIBUTING.md, Standards]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection.

### REQ-OSS-003 Shared data schema

- **Statement:** The project shall define an open schema for material inputs, boundary conditions and results, so contributors can use the models without recreating data structures.
- **Rationale:** A shared format lets contributors work on the models without copying each other's data structures.
- **Source:** [ISSUE_PLAN.md](ISSUE_PLAN.md) (open data schema); GitHub issue #5
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Test (schema validation of configuration files); Inspection.

### REQ-OSS-004 Modularity

- **Statement:** The concept shall be modular, so that software, control algorithms, head mechanics and process data can each advance independently.
- **Rationale:** The white paper says the concept is deliberately modular so that work can proceed in parallel.
- **Source:** [WP §3]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (interface review as the design develops).

## REQ-CMR: Commercial and positioning

What the project needs in order to be taken seriously by funders and partners. The CMR group name comes from the earlier REQUIREMENTS.md, where it covered commercial and governance needs.

### REQ-CMR-001 No unsupported claims

- **Statement:** The project shall not present simulated, estimated or assumed values as measured results, and shall not present unmeasured figures as performance claims in public or funding material.
- **Rationale:** Funders and collaborators need to be able to trust what the project says. No performance figures have been measured yet.
- **Source:** [CONTRIBUTING.md, Standards]; [partnering/02 §2.3]
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (review of public documents and funding material).

### REQ-CMR-002 Evidence trail for funding

- **Statement:** The project shall keep a traceable link from each requirement to the analysis or test that addresses it, so that evidence suitable for TRL 1 to 4 funding routes can be shown.
- **Rationale:** Early-stage work (modelling, breadboard, process windows) is suited to programmes that support TRL 1 to 4 ideas. Applications need evidence, not assertions. This restores the intent of the earlier REQ-CMR-001.
- **Source:** [WP §5]; Earlier REQUIREMENTS.md (git history)
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (traceability review, for example a table linking requirement IDs to issues and results).

### REQ-CMR-003 Risk register

- **Statement:** The project shall maintain a risk register covering at least the risks listed in the white paper: contact reliability and cold-welding, metal vapour and spatter, cooler-to-radiator heat rejection, material property qualification and feedstock mass logistics. The register shall record likelihood, impact, and how each test addresses the risk.
- **Rationale:** These risks are acknowledged in the white paper and form the core of the proposed experimental programme.
- **Source:** [WP §6]; GitHub issue #13
- **Basis:** Stated
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (RISKS.md exists, is current and is linked).

### REQ-CMR-004 Differentiation stated and evidence-based

- **Statement:** The project shall state how the concept differs by design from metal additive manufacturing already demonstrated for space, using public sources, and shall make no claim of measured advantage, novelty or freedom to operate until evidence supports it. Proposals for major changes shall state the gap in the current requirements and their expected impact.
- **Rationale:** Funders and partners need to see what is different. This is REQ-CMR-004, the competitive-advantage requirement that earlier guidelines cited for proposals. It is now tied to public sources and to the concept-stage limits in partnering/02 §2.3.
- **Source:** [partnering/02 §2.1 to §2.3]; [CONTRIBUTING.md, How to contribute step 3]; Earlier CONTRIBUTION_GUIDELINES.md (git history)
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection (review of docs/partnering/02-technical-differentiation.md and design proposals).

### REQ-CMR-005 Partner capabilities needed

- **Statement:** The project shall record the capabilities it needs from academic or industry partners, such as vacuum-chamber access and welding or additive manufacturing expertise.
- **Rationale:** The white paper names engagement with funding routes and potential partners as a next step. Recording the needs helps those conversations, without naming partners the project has not agreed.
- **Source:** [WP §5]; [WP §7]; GitHub issue #14
- **Basis:** Derived
- **Status:** Concept (TRL 1), unverified
- **Verification intent:** Inspection.

## Revision history

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | December 2026 | First baseline, drafted for design authority review (GitHub issue #1). |
| 0.2 | December 2026 | Derived requirements for the electrical return (REQ-PRC-007), the laser optic (REQ-PRC-008), conductance and cold-welding as one problem (REQ-HEAD-009), recuperator accounting (REQ-THM-006), and a single reference configuration (REQ-SCI-010). Rationale clarified for the straight-bead-first model and for un-clamping as a breadboard state. |
| 0.3 | December 2026 | Derived requirement REQ-PRC-009: metal joins through the laser-held bridge and is not transferred across an electrical arc. Arc-transfer spatter is designed out. Vapour recoil and a snapped bridge remain open. |
| 0.4 | December 2026 | Puddle temperature window. `boiling_point_K` is the upper bound and `melting_point_K` is the liquidity point. The vacuum vapour limit inside that window remains TBD. |
