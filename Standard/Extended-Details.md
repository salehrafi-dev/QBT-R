# CNT@h-BN: Extended Details

The original CH-BT concept: a multi-walled carbon nanotube (MWCNT) core inside a hexagonal boron nitride (h-BN) shell, revised here with a quasi-ballistic model. See [QBT-Details.md](../QBT-Details.md) for the overview and [CH-BT](https://github.com/Rverseking/CH-BT) for the original.

> **Status:** Theoretical and preliminary. Not experimentally validated. Parameters marked *assumed* are not sourced.

## 1. Structure (CH-BT primary embodiment)

| Part | Spec | Role |
|---|---|---|
| Core | 8.4 nm MWCNT | Low-dimensional conductor with a long MFP |
| Shell | 4.8 nm h-BN, Eg > 3 eV | Wide-bandgap jacket; no dangling bonds; confines carriers |

CH-BT's claimed scope for the core: SWCNTs and MWCNTs from 2 to 15 nm, carbyne, and rolled graphene nanoribbons. For the shell: h-BN, B-C-N allotropes, and similar wide-bandgap hexagonal layered materials. The footprint is about 18 nm for the primary embodiment.

## 2. What QBT-R changes

CH-BT states transport as Landauer-Büttiker with L ≪ λ_eff (fully ballistic). QBT-R keeps the framework but writes the quasi-ballistic form, so segments with L comparable to λ_eff are covered:

```
R_wall = ( h / (2 e² · N_ch(d)) ) · ( 1 + L / λ_eff(d) )
```

## 3. Model parameters

| Parameter | Value | Status |
|---|---|---|
| h/2e² | 12.9 kΩ | constant |
| Channels per wall | N(d) = max(2/3, a·T·d + b), a = 3.87e-4 nm⁻¹K⁻¹, b = 0.2 | Naeemi-Meindl style fit; **to be verified** |
| λ_eff | 1000 × wall diameter | *assumed* |
| Wall spacing | 0.34 nm | typical |
| Inner diameter | Do / 2 (4.2 nm for the 8.4 nm tube, 7 walls) | *assumed* |
| Walls | conduct in parallel | assumed ideal |

## 4. Results (300 K)

### 4.1 Primary embodiment, 8.4 nm core, 7 walls

| Length | All walls conduct | Outer wall only |
|---|---|---|
| 10 nm | 1.97 kΩ | 11.0 kΩ |
| 100 nm | 2.00 kΩ | 11.1 kΩ |
| 1 µm | 2.27 kΩ | 12.3 kΩ |
| 10 µm | 5.0 kΩ | 24.1 kΩ |

### 4.2 Outer diameter sweep (inner = Do/2)

| Do | Walls | All-wall, 100 nm | All-wall, 1 µm | Outer-only, 100 nm | Outer-only, 1 µm | Footprint |
|---|---|---|---|---|---|---|
| 2.0 nm | 2 | 10.3 kΩ | 15.7 kΩ | 20.3 kΩ | 29.0 kΩ | 11.6 nm |
| 4.0 nm | 4 | 5.0 kΩ | 6.5 kΩ | 19.8 kΩ | 24.2 kΩ | 13.6 nm |
| 6.0 nm | 5 | 3.5 kΩ | 4.2 kΩ | 14.6 kΩ | 16.8 kΩ | 15.6 nm |
| 8.4 nm | 7 | 2.0 kΩ | 2.3 kΩ | 11.1 kΩ | 12.3 kΩ | 18.0 nm |
| 10 nm | 8 | 1.5 kΩ | 1.7 kΩ | 9.6 kΩ | 10.4 kΩ | 19.6 nm |
| 12 nm | 10 | 1.1 kΩ | 1.2 kΩ | 8.2 kΩ | 8.8 kΩ | 21.6 nm |
| 15 nm | 12 | 720 Ω | 777 Ω | 6.7 kΩ | 7.1 kΩ | 24.6 nm |

## 5. Observations

- **The contact floor is high.** Each wall contributes only a few channels, so the all-wall floor at 8.4 nm is about 2 kΩ. That is roughly 10× the MoGraphite floor (~172 Ω).
- **Contacting only the outer wall is costly.** At 8.4 nm it is about 5.6× worse than all walls. Which case applies depends on the contact scheme, which the original CH-BT does not specify.
- **R falls with diameter** because wider tubes have more walls and more channels. Within this model the h-BN shell thickness has **no** effect on R, since the shell is non-conducting and only sets footprint. A shell-dependent term (boundary quality, leakage, thermal) would be needed to optimize it.
- **Versus Cu:** at lengths up to ~1 µm Cu (0.77-1.5 kΩ at 1 µm for the reference wire) beats this CNT wire. At 10 µm with all walls contacted (5.0 kΩ vs 7.7-15.4 kΩ), the CNT wire can win, but only if every wall is contacted.

## 6. Why QBT-R moved on from this layout

- **van der Waals interactions** between layers complicate integration and contacting.
- **Limited BEOL CMOS compatibility** for CNT placement, growth, and crystalline h-BN deposition.
- **High contact floor** compared with a multilayer graphene body, as shown above.

These motivate the [MoGraphite@a-BN](../CMOS-Compatible/MoGraphite-aBN/Details.md) variant. CNT@h-BN remains in the repo as the original concept and as a reference.

## 7. Limitations

- The channel fit, λ_eff = 1000 × d, and the inner diameter are assumptions.
- No inter-wall tunneling, wall chirality, or defect scattering is modeled.
- Temperature dependence of λ_eff is not included.
- No experimental validation.
