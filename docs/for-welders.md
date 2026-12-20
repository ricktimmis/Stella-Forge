# For welders and hands-on engineers

## Who this page is for

This page is for people who have run a bead and have not done the mathematics. The formal version is the [modelling specification](../modeling_spec.md). The hardware arrangement is the [reference configuration](../REFERENCE_CONFIGURATION.md). Requirements are in [REQUIREMENTS.md](../REQUIREMENTS.md).

Nothing here has been measured. The worked numbers are a shop-sized illustration, so the units mean something. They are not a weld procedure, not a result, and not a grade datasheet. Stella Forge is at TRL 1.

## What the head is doing

A small liquid bead travels with the head.

The wire is heated in the stickout by its own resistance, the same I²R you feel when a stainless stickout starts to glow. That resistive heating is meant to do most of the melting. A low-power laser holds the puddle and the liquid bridge: it keeps the bead from balling or snapping. It is not a keyhole welding laser, and it is not there to melt the wire on its own.

There is no welding arc. In MIG and MAG the metal crosses an electrical plasma, and spatter is what that crossing throws off. In short-circuit transfer the bridge necks, the arc re-strikes, and the pinch throws droplets. In globular transfer the drop grows larger than the wire and the arc flings it. This head does not do that. The wire arrives hot from the stickout and joins a small liquid bead that the laser is holding. There is no plasma column between the wire and the work, so there is no arc re-strike and no arc pressure on a transferring drop. That is an advantage of the process as designed. It has not been measured.

Two other ways of throwing metal are still open, and they are not MIG spatter. If the puddle boils, vapour recoil can kick a droplet off. If the liquid bridge snaps, it can throw a drop, the way a filler that breaks free of a TIG puddle can flick. Keeping that bridge is the laser's job (REQ-PRC-004, RSK-010). A fault arc at the electrical return, if that contact breaks, is a different event. It is not the welding arc, and it is still a risk (RSK-003).

The model carries boiling as a temperature window. The puddle has to be hotter than the liquidity point and cooler than boiling. In the input file those are `melting_point_K`, 1673 K, about 1400°C, and `boiling_point_K`, 3134 K, about 2861°C. The lower number is the estimated liquidity point of the chromium steel. The upper number is the 1-atmosphere boiling point of pure iron, used as the ceiling because a stainless alloy does not have a single boiling point. A result on or above that ceiling has boiled. In vacuum you can lose metal to evaporation before you ever reach it, the way a chamber weld fumes well below the temperature where the same steel would boil in the shop. So 2861°C is the upper bound the model must not cross, and it is not a target. A tighter vacuum limit will be set inside the same window when the alloy's vapour pressure is cited (REQ-PRC-005, RSK-004).

The head does not heat a long length of bead in one go. In `artifacts.sim/fea_config.yaml` the feature length is 100 mm. That is the length of the run being talked about, the way a coupon has a length. It is not the length of the puddle. A calculation that heats all 100 mm at once is a torch left sitting still until the coupon is one temperature. That calculation cannot tell you a travel speed, and it is not this process.

## Bench language and specification language

| What you do at the bench | What the specification calls it |
| --- | --- |
| Wire diameter and wire-feed speed | Grams per second to be melted |
| Stickout current heating the wire before it reaches the puddle | Resistive heating. This is the bulk of the melting energy (REQ-PRC-002). |
| A small, stable puddle, not a keyhole | The low-power laser, holding the liquid bridge (REQ-PRC-003, REQ-PRC-004). |
| MIG spatter from the arc | Absent by design. There is no plasma column transferring the metal (REQ-PRC-009). A boiling puddle or a snapped bridge can still throw a droplet. |
| Travel speed | How that power is spread along the joint, in kJ/mm |
| Preheat on the metal ahead of the puddle | The leading contact shoes |
| A chill on the bead just laid, and the wait before you come back | The trailing shoes, and the buffer time between passes |
| The colour of the bead: hottest under the torch, a tail behind it | Temperature along the joint, T(x), in the frame that moves with the head |

Current enters the wire through a contact tip, as on a MIG torch. It returns through a separate contact on the work. The preheat and chill shoes do not carry that current. A sliding return in vacuum can arc.

## Three heat accounts

Keep these separate. Mixing them is how a power saving gets overstated.

1. **Heating and melting the wire.** Raise the incoming wire to melting temperature, then melt it. This is paid for by the current in the stickout and by the laser.
2. **Heat that enters the coupon.** Most of the heat of an ordinary weld ends up in the plate rather than in the filler. The same is true here for whatever does not stay in the wire or conduct back up the stickout into the torch.
3. **Heat the trailing shoe picks up.** The shoe behind the bead is a chill bar being dragged. The shoe ahead is a preheat being dragged. A heat pipe, a copper strap or a small pumped loop tries to use the heat picked up behind as the preheat in front. That is a recuperator. It can warm the plate ahead. It does not melt the wire. As the plate ahead gets hotter, the temperature difference that drives the loop gets smaller, so the heat recovered has to be stated against the preheat, not as one efficiency number.

## A shop-sized illustration

Every figure below is an assumption chosen so a welder can judge the parish. Change any of them and the watts change. None of them is in `fea_config.yaml` except the density, the specific heat and the melting point, and those three are estimates for a chromium steel, not a datasheet for a named grade.

| Knob | Value used here | Why this value |
| --- | --- | --- |
| Wire | 0.8 mm chromium steel | A familiar stainless wire size. The alloy family matches the baseline. The grade is not chosen (GitHub issue #9). |
| Stickout | 15 mm | A short stickout, so the resistance is the wire and not a long free length. |
| Current | 100 A | A modest current for 0.8 mm wire. |
| Resistivity | 7.2×10⁻⁷ Ω·m | A typical room-temperature value for an austenitic stainless steel. It is not taken from a grade datasheet. Hot wire resists more, so a glowing stickout dissipates more than the figure below. |
| Laser | 40 W | An illustration of "low power": tens of watts on the bridge, not kilowatts. |
| Travel speed | 5 mm/s | A slow, controlled stringer. |
| Bead | 0.7 mm thick × 2 mm wide | The thickness matches the 0.7 mm in `fea_config.yaml`. The width is assumed. A real bead is not a rectangle. |
| Density | 7800 kg/m³ | The estimate in `fea_config.yaml`. |
| Specific heat | 500 J/(kg·K) | The estimate in `fea_config.yaml`. Held constant. It is not the latent heat. |
| Temperatures | 20°C up to 1400°C | 1400°C is the estimated melting point in the file (1673 K). The 20°C start is an illustration. |
| Latent heat | 270 kJ/kg | A textbook order of magnitude for steel. It is not in the input file. |

**Stickout power.** Wire area is π × (0.4 mm)² = 0.503 mm² = 5.03×10⁻⁷ m². Resistance of the 15 mm stickout is resistivity × length / area = 0.0215 Ω. At 100 A the stickout dissipates 100² × 0.0215 = 215 W. That is I²R in the wire before any laser.

**Melting the deposit.** A 0.7 mm × 2 mm section at 5 mm/s is 7.0 mm³/s. At 7800 kg/m³ that is 5.46×10⁻⁵ kg/s. Heating that metal through 1380°C at 500 J/(kg·K) is 37.7 W. Melting it at 270 kJ/kg is a further 14.7 W. Together, 52 W.

The wire feed that supplies this bead is 7.0 mm³/s divided by 0.503 mm², which is 13.9 mm/s, or 0.84 m/min. That is a slow pushed filler, closer to a mechanised TIG wire speed than to spray MIG at several metres per minute. The illustration is a small precise bead, not a structural fillet.

**What the orders of magnitude say.** A couple of hundred watts in the stickout is already the right size to deliver this wire to the puddle hot. About 52 W of that is the wire's own heating and melting. A 40 W laser is then a control flame on the bridge. Some of the stickout heat conducts back up the wire into the torch instead of arriving at the puddle. The split has not been measured.

**The figure that does not belong.** `fea_config.yaml` contains `deposition_flux_W_per_mm2: 2000`. The file has no spot area, so that number cannot be turned into watts. Over a 1 mm² spot it would be 2 kW, which is a keyhole. That is a different process from the bead described on this page. Do not use 2000 W/mm² as the power of this illustration.

**Heat input, as an upper picture only.** If the whole 215 W and the whole 40 W were deposited at the joint, 255 W at 5 mm/s would be 51 J/mm, about 0.05 kJ/mm. A structural MIG fillet is often many times that. This illustration is a small stringer. Because some stickout heat never reaches the joint, 0.05 kJ/mm is a ceiling for these knobs, not a measured heat input.

## Vacuum, in shop language

In air the bead cools into the plate and into the draught. In vacuum there is no draught. The bead stays hot the way a bead stays hot on thin sheet: the heat has nowhere to go except into the metal and, eventually, by glowing.

The shoe behind the puddle is a chill bar you drag. The shoe ahead is a preheat you drag. Linking them is an attempt to use the heat the chill bar picks up as the preheat, instead of letting it all soak into the coupon.

You have already seen a clamp that looks tight and still does not sink heat, because of scale or a gap. In hard vacuum the scale is absent. A shoe that touches clean, bare steel firmly enough to move real heat is also a shoe that can cold-weld or gall. The thermal bite and the mechanical bite are one contact. The [risk register](../RISKS.md) records that pair as RSK-001 and RSK-002. No pad material has been chosen. Copper shoes are allowed on the straight breadboard coupon because copper is a familiar chill and it is dissimilar to the steel. Copper is not the flight pad, and it is not the electrical return.

## Why the first sum is a straight bead

The product is a curved shell. The first sum is still a straight bead on a coupon. At centimetre scale a gentle curve barely changes how heat soaks into the plate. That is a judgement, not a measurement. The curved bead comes second and is what checks the judgement. Details are Case A and Case B in the modelling specification.

## What the mathematics is for

You already balance travel speed, stickout and interpass temperature by eye. The mathematics writes that balance down so it can be repeated when nobody can stand and watch the puddle.

The first sum is the three accounts above, in watts and in kJ/mm, with every knob stated. A picture of temperature along the joint, hottest at the puddle and tailed out behind it, comes after that balance closes. A finite-element mesh comes after both. A mesh cannot invent the wire diameter, the current or the travel speed. Those are welding choices, and until they are written into the input file an energy balance cannot be closed (GitHub issue #22).

If you have run beads in this parish and these knobs are wrong, say so. Wire diameter, stickout, current, laser power, travel speed and bead width are open assumptions. Correcting them is useful work.
