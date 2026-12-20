# Reference configuration

## Purpose

This is the single configuration that thermal models, the vacuum breadboard and design arguments use, unless a study says how it departs from it. It is a concept definition at TRL 1. No value in it has been measured, and none is a performance claim.

The numbered requirements are in [REQUIREMENTS.md](REQUIREMENTS.md). This file says which physical arrangement those requirements refer to. [modeling_spec.md](modeling_spec.md) says how the first models represent it. [For welders and hands-on engineers](docs/for-welders.md) says the same arrangement in bench language.

## Near-term product

The head prints a curved metal shell from wire. The near-term objects are a single bead, then a curved demonstrator at centimetre to decimetre scale (REQ-GEO-005).

A closed pressure vessel, a hatch, a penetration or a structural joint is not a product of this head. Those features need a later joining or machining step. The long-term shipyard in [VISION.md](VISION.md) is outside this configuration.

## Baseline alloy

The baseline alloy family is a chromium steel, recorded in `artifacts.sim/fea_config.yaml` as `Cr-Steel_Estimated`. That family includes the stainless-steel wire used by the ESA Metal 3D Printer on the ISS.

Chromium steel is the baseline for two reasons. The ISS demonstration used stainless wire, so there is a public vacuum-adjacent result to compare with. Steels near their melting point produce far less metal vapour than aluminium, and hard vacuum makes evaporation a process limit (REQ-PRC-005).

The numbers in `fea_config.yaml` are estimates. They are not a grade datasheet. Naming a grade and citing temperature-dependent properties is GitHub issue #9. Other alloys may be compared after a process window exists for this baseline (REQ-PRC-006). Aluminium is not the baseline.

## Reference head

The head travels pre-heater first along the workpiece.

| Zone | What it does | What it is not |
| --- | --- | --- |
| 1. Pre-heater | Contact pads warm the substrate ahead of the bead by conduction. | Not a radiant heater, and not the electrical return. |
| 2. Deposition | Resistive heating of the wire does the bulk of the melting. A low-power laser holds the melt pool and the liquid bridge. Metal joins the bead through that bridge. | Not an electrical welding arc, so arc-transfer spatter is not part of the process (REQ-PRC-009). Not a high-power laser that melts the wire on its own, and not an electron beam. Electron-beam freeform fabrication remains the comparison in [docs/partnering/02-technical-differentiation.md](docs/partnering/02-technical-differentiation.md). |
| 3. Cooler | Contact pads trail on the fresh bead and extract heat, to set the cooling rate. | Not a refrigerator. It is the hot side of the recuperator. |

Current enters the wire through a contact tip ahead of the melt. It returns through a separate contact on the workpiece. The thermal pads do not carry that current. A sliding return in vacuum can arc, and the pad material that conducts heat well is not automatically the material that should carry current (REQ-PRC-007).

The laser optic has to keep working while metal vapour is present. Hard vacuum removes the gas that would otherwise scatter or blow the plume, and vapour can condense on a window (REQ-PRC-008). Keeping the laser small is part of how the optic stays protectable. What power counts as low is TBD.

## Heat recovery

The loop is a recuperator. The cooler sits on the fresh bead, which is the hot side. The pre-heater sits on the substrate ahead, which is the cold side. A heat pipe, a conductive path or a small pumped loop can move heat in that direction. Which of the three is used is a trade (REQ-THM-001, GitHub issue #8).

Recovered heat warms the substrate. It does not pay the energy required to heat and melt the incoming wire. As the preheat rises, the temperature difference that drives the recuperator falls, so recovered power has to be reported against the preheat level, not as one efficiency (REQ-THM-006). No fraction of power saved is claimed (REQ-THM-002).

## The contact problem

Thermal contact conductance and cold-welding are one interface (REQ-HEAD-009).

High conductance in vacuum wants clean metal, enough pressure, and a small real area of contact. Those are also the conditions in which clean metal surfaces cold-weld or gall, especially under continuous motion with no oxide film. A coating or a ceramic face that prevents welding adds a thermal resistance. No pad material, coating or contact pressure has been chosen. The breadboard has to report heat flow and surface damage together.

Contact force is applied by the head. Microgravity provides no seating force (REQ-HEAD-005).

## Breadboard simplification

The first hardware and the first thermal model are a straight bead on a metal coupon, with instrumented contact shoes. That arrangement stands in for the traveling head. It is not a second concept.

| Reference head | Breadboard |
| --- | --- |
| Travels on a curved shell, pre-heater leading, cooler trailing | Straight coupon. Curvature is omitted on the judgement that, at centimetre scale, it is a small correction to conduction into the coupon. That judgement is unchecked. The curved bead required by REQ-SCI-001 comes after the straight bead and is what checks it. |
| Stays in contact during a pass (REQ-GEO-003) | Shoes may be un-clamped between passes so the thermal lag of the pads can be measured (REQ-THM-005). A model has to say which of the two it represents. |
| Pad material TBD | A copper shoe is an allowed breadboard assumption. Copper is dissimilar to the steel coupon and is a plausible thermal strap. It is not the flight pad material. |
| Separate electrical return | The return is a separate contact even on the coupon. |

## What the first studies have to produce

No figures exist yet. The studies have to produce these, each labelled as simulated or measured, and each with its assumptions stated:

- Travel speed and peak temperature for the baseline alloy.
- Heat flow through the pre-heater pads and the cooler pads.
- Recovered power against preheat level, beside a no-recovery case.
- Whether the peak puddle temperature stays above the liquidity point and below the boiling point in the input file. The boiling point is a ceiling. In vacuum the useful limit is lower, and that tighter value is not yet set.
- Evidence of cold-welding, galling or arcing at the contacts after repeated motion in vacuum.

## Departures

A model, test or proposal that changes the alloy family, combines the electrical return with the thermal pads, uses the laser for bulk melting, or treats the coupon shoes as the flight head, has to say so at the start. Silent departure is how two contributors model two different machines.
