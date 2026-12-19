# Project issue plan

GitHub issues are the live list. This file says what the early plan items became, and which description to use when an old note disagrees with the reference configuration.

The arrangement under study is [REFERENCE_CONFIGURATION.md](REFERENCE_CONFIGURATION.md). How the first models represent it is [modeling_spec.md](modeling_spec.md).

## Goal

A simulated baseline that can be checked, with every figure labelled as an assumption or a simulation. No measured performance is claimed.

## Technical modelling

### Steady bead (GitHub issue #6)

A moving-source model of one bead, straight coupon first, curved substrate second. Outputs are T(x) in the frame of the head, travel speed, peak temperature and pad heat flows.

The old wording of this item asked for thermal equilibrium of a static 100 mm bead, with copper clamps as the coupling. A static flux cannot produce a travel speed. Copper shoes are allowed on the breadboard coupon. They are not the flight pad, and they are not the electrical return. See the modelling specification.

### Deposition-to-travel transient (GitHub issue #7)

Time-dependent passage from deposition to travel. The traveling head stays in contact. The breadboard may un-clamp its shoes between passes. A script says which of the two it is. Buffer time is an output, with the assumptions stated.

### Heat-recovery loop (GitHub issue #8)

Lumped comparison of a heat pipe, a conductive path and a small loop against a no-recovery case. Recovered power is reported against preheat level. Melt energy is a separate account.

## Infrastructure

| Plan item | GitHub issue | State |
| --- | --- | --- |
| Open data schema | [#5](https://github.com/ricktimmis/Stella-Forge/issues/5) | Closed. Schema and loader are in the repository. The schema still cannot close an energy balance (spot area, wire diameter, latent heat, contact pressure): issue #22. |
| Repository, lint and tests | [#3](https://github.com/ricktimmis/Stella-Forge/issues/3), [#4](https://github.com/ricktimmis/Stella-Forge/issues/4) | Closed. |
| Requirements baseline | [#1](https://github.com/ricktimmis/Stella-Forge/issues/1) | Closed. [REQUIREMENTS.md](REQUIREMENTS.md). |
| Modelling specification | [#2](https://github.com/ricktimmis/Stella-Forge/issues/2) | [modeling_spec.md](modeling_spec.md). |
| Risk register | [#13](https://github.com/ricktimmis/Stella-Forge/issues/13) | [RISKS.md](RISKS.md). |
