# Risk register

## Status

Planning judgements at TRL 1. Likelihood and impact are Low, Medium or High so that tests can be ordered. They are not measured probabilities. No row is a claim that the failure has been seen, or that a mitigation works.

The experimental programme exists to retire these risks. The white paper list is [WP §6]. Rows marked Derived were identified while writing the reference configuration and are not yet in the white paper. Requirements are in [REQUIREMENTS.md](REQUIREMENTS.md). The arrangement under test is the [reference configuration](REFERENCE_CONFIGURATION.md).

| ID | Risk | Likelihood | Impact | What addresses it |
| --- | --- | --- | --- | --- |
| RSK-001 | Bare contact surfaces cold-weld or gall under motion in vacuum, so the head sticks or the surface is destroyed. | High | High | Vacuum breadboard with repeated motion (REQ-HEAD-007, issues #14 and #15). Record surface damage after each run. |
| RSK-002 | A cold-weld mitigation that works also starves the pads of thermal conductance, so the recuperator and the cooling-rate control fail together. | High | High | Same breadboard and the lumped loop model (REQ-HEAD-009, issue #8). Report heat flow and surface damage in one note. |
| RSK-003 | The electrical return arcs or welds. Resistive heating needs a closed circuit, and a sliding contact in vacuum is an arc source. | Medium | High | Return contact drawn separately from the thermal pads and tested carrying current in vacuum (REQ-PRC-007, issue #15). |
| RSK-004 | Metal vapour, or droplets thrown by vapour recoil or by a snapped liquid bridge, contaminates contacts and the chamber, or the pool boils. This is not MIG arc-spatter. The process has no plasma column transferring the metal (REQ-PRC-009). | Medium for the chromium-steel baseline. High if the feedstock is aluminium. | Medium on a demonstrator. High if contacts or the optic are lost. | Peak temperature held against a vapour limit (REQ-PRC-005). Vacuum bead tests with mass-loss or witness plates (issues #12 and #14). Alloy properties from issue #9. |
| RSK-005 | Vapour condenses on the laser optic and melt-pool control is lost. | Medium | High | Optic or witness window in the vacuum test (REQ-PRC-008, issue #12). The laser stays the control source, not the bulk heat. |
| RSK-006 | Heat extracted at the bead cannot be rejected by radiation once the process is larger than a demonstrator. | Low for the centimetre-to-decimetre demonstrator. High at shipyard scale. | High for any claim beyond the demonstrator. | Radiative balance in the thermal models (REQ-THM-004). Demonstrator-scale rejection measured only when a breadboard exists. |
| RSK-007 | Printed material is treated as structurally qualified before strength, porosity and geometry have been measured. | High if a structural claim is made now. | High | No structural claim in public or funding material (REQ-CMR-001). Measurement plan agreed before demonstrator prints (REQ-SCI-008, issue #17). |
| RSK-008 | Wire mass, not the printer, limits anything beyond small demonstrators. | High for anything above demonstrator scale. | High for the long-term claim. Low for the near-term bead. | Mass and launch assumptions written down before any larger claim (REQ-SCI-009). |
| RSK-009 | The recuperator moves too little heat to matter, or it is described as paying for melting. | Medium. Unmeasured. | Medium. The head can still be useful. The power story changes. | Lumped model against a no-recovery case, recovered power reported against preheat (REQ-THM-002, REQ-THM-006, issue #8). |
| RSK-010 | The liquid bridge between wire and workpiece is unstable in vacuum, so the bead balls or breaks. | Medium | High | Bridge observed in the vacuum bead tests (REQ-PRC-004, issue #12). |
| RSK-011 | A ground test in poor vacuum, or one that relies on the coupon's weight for contact force, is taken as evidence about orbit. | High | High | Chamber pressure and contact-force method written into the test plan (REQ-ENV-001, REQ-ENV-002, issues #12 and #14). Models omit buoyancy. |

## How to change this register

Add a row. Do not reuse an ID. Say whether the row is from the white paper or Derived, and which test or model is supposed to retire it. Score changes belong in the same pull request as the evidence that justifies them, and the evidence has to be labelled as a judgement, a simulation or a measurement.
