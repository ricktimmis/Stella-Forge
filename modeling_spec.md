# Modelling specification

## Status

TRL 1. Nothing in this file has been solved, measured or claimed as performance. `artifacts.sim/fea_config.yaml` is an input sketch of estimates and assumptions. The repository has a schema and a loader. It does not yet have a thermal solver.

The arrangement being modelled is the [reference configuration](REFERENCE_CONFIGURATION.md). Requirements are in [REQUIREMENTS.md](REQUIREMENTS.md). If you weld for a living and you do not model for a living, read [For welders and hands-on engineers](docs/for-welders.md) first. It is the same process in bench language, including a shop-sized illustration. The illustration is not an input to the solver.

## Cases

Two cases. Case A is first.

| Case | Geometry | Why it is in that order |
| --- | --- | --- |
| **A. Straight bead** | A bead along a flat coupon, shoes in contact. | Judgement, not a measured result: curvature is a small correction to conduction into the coupon at centimetre scale. Case A is where travel speed, peak temperature and pad heat flows can be wrong. Case B checks the judgement. |
| **B. Curved bead** | The same bead on a spherical or elliptical substrate. | This is the concept geometry (REQ-SCI-001, REQ-GEO-001, GitHub issue #6, roadmap step 3). It follows Case A. It is not a different process. |

Both cases use the baseline chromium steel. A study of another alloy is a departure from the reference configuration.

## Geometry in the input file

`fea_config.yaml` sets a feature length of 100 mm and a bead thickness of 0.7 mm. Those are assumptions about the modelled feature, not measured bead dimensions. The 100 mm is the length of the run, not the length of the liquid pool. The pool is a small bead moving with the head. Heating that whole length at once is not the process. See [For welders and hands-on engineers](docs/for-welders.md).

The file does not record wire diameter, spot area, contact area or curvature. Those omissions are GitHub issue #22. Until they are filled, an energy balance cannot be closed. Do not invent them inside a solver script and leave the input file unchanged.

## Parameters

Every value below is copied from `artifacts.sim/fea_config.yaml`. Estimated means a round number for a chromium steel or a spacecraft surface. Assumed means a boundary condition chosen so that a model can run. Neither word means measured.

| Key | Value | Label | What a model must not do with it |
| --- | --- | --- | --- |
| `material` | `Cr-Steel_Estimated` | Estimated | Treat it as a grade datasheet. Citing a real grade is issue #9. |
| `density_kg_m3` | 7800 | Estimated | Use it above the melting point without saying the property is constant. |
| `specific_heat_J_kgK` | 500 | Estimated | Use it as the latent heat. Latent heat is a separate term and is not in the file. |
| `thermal_conductivity_W_mK` | 20 | Estimated | Treat 20 W/(m·K) as true near the melt. Conductivity of these steels changes with temperature. |
| `melting_point_K` | 1673 | Estimated | Treat a single temperature as the solidus and the liquidus. |
| `deposition_flux_W_per_mm2` | 2000 | Assumed | Convert it to watts. The schema has no spot area. As an illustration of the unit only, 2000 W/mm² over 1 mm² is 2 kW, which is a high-power laser spot and not the low-power control laser in REQ-PRC-003. |
| `coupling_coefficient_W_m2K` | 15000 | Assumed | Treat it as known contact conductance. The file has no contact pressure, and vacuum conductance depends on pressure, roughness and surface film (REQ-HEAD-009). |
| `external_emissivity` | 0.6 | Estimated | Spend the study on the sink temperature. For a small bead, conduction into the coupon dominates radiation until the surface is very hot. |
| `external_sink_temp_K` | 250 | Estimated | Quote it as the orbital environment of a particular platform. No platform is defined (REQ-ENV-003). |

Constant properties are acceptable in Case A if the output says they are constant. The deposition term has to be a moving source. A static flux applied along the whole 100 mm bead produces an equilibrium temperature. It does not produce a travel speed. `workflow_goal` in the input file asks for a maximum sustained print velocity, and a static solve cannot answer that.

Melt energy is not in the recovered-heat term. Heating the wire, melting it, and warming the substrate are three accounts (REQ-THM-006).

## Steady state

Case A, steady in the frame that moves with the head.

- The pre-heater shoes lead, the deposition zone follows, and the cooler shoes trail on the fresh bead.
- Deposition power is concentrated at the moving source. State the spot area or the power in watts. Do not leave the input as a bare flux.
- Pads couple to the coupon with an `h` that is tied to a stated contact pressure, even if that pressure is an assumption.
- Radiation from the free surface uses the emissivity and the sink temperature in the table.

Outputs, labelled simulated:

- Temperature along the coupon, T(x), in the moving frame.
- Travel speed at which the peak stays below the vapour limit for this alloy. The limit itself is TBD (REQ-PRC-005).
- Heat flow into the pre-heater pads and out of the cooler pads.

GitHub issue #6 asks for a reproducible script and these profiles. The curved substrate in that issue is Case B, run with the same power and the same pads after Case A exists.

## Transient

The transient case is the passage from deposition to travel (REQ-THM-005, GitHub issue #7).

Two representations. A script has to name which one it is.

1. **Traveling head.** The pads stay in contact and move. Deposition power turns on and off. This is the reference head.
2. **Breadboard.** The shoes un-clamp between passes. The model removes the deposition power and the pad coupling, and it includes the thermal mass of the shoes. Copper shoes are allowed here, as a breadboard material, and the output has to name that choice. Copper is not the flight pad.

The buffer time before the next pass is an output. It is not a requirement value. Report it with the assumptions that produced it.

## Heat-recovery loop

A separate lumped model of the recuperator (GitHub issue #8), not a substitute for the bead model.

- Heat enters the loop from the cooler shoes on the fresh bead.
- Heat leaves the loop into the pre-heater shoes on the cooler substrate ahead.
- Compare a heat pipe, a solid conductive path and a small pumped loop against a no-recovery case.
- Report recovered power against preheat temperature. One efficiency number is not the result.
- State the conductance assumed at each shoe. If a cold-weld mitigation lowers that conductance, show the power consequence in the same note (REQ-HEAD-009).

No fraction of orbital power saved is claimed.

## Open questions

These block a closed energy balance. They are listed so a contributor does not fill them silently.

- Spot area or deposited power, wire diameter, latent heat and contact pressure are not in the schema (issue #22).
- The vapour-limit temperature for the baseline alloy is unset (REQ-PRC-005, issue #9).
- Pad area, shoe thermal mass and contact force are unset (issue #15).
- Whether 2000 W/mm² remains in `fea_config.yaml` once a spot area exists. Replacing it is a later change, with the new value labelled as an assumption.

## What a result file must say

The `results` object in the schema holds T(x) and a maximum print velocity. A result committed to the repository also names the solver, states that the result is simulated, repeats the assumptions that the schema does not store, and says Case A or Case B. A file that validates against the schema can still be the wrong machine. Validation is not a physics check.
