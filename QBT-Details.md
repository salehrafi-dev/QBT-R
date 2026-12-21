# QBT-R: Mo-Contacted Multilayer Graphene @ a-BN Quasi-Ballistic Interconnect

**MoGraphite@a-BN for sub-2nm (20 Å) BEOL nodes. Revised from [CH-BT](https://github.com/Rverseking/CH-BT).**

> **Status:** Theoretical and preliminary. Not experimentally validated. All numbers are model estimates under the assumptions in [Section 8](#8-assumptions-risks-and-limitations).

## Contents

0. [Relationship to CH-BT](#0-relationship-to-ch-bt)
1. [Field and target bottleneck](#1-field-and-target-bottleneck)
2. [Main variant: MoGraphite@a-BN](#2-main-variant-mographiteabn)
3. [The two variants](#3-the-two-variants)
4. [Physical channel regime and mechanics](#4-physical-channel-regime-and-mechanics)
5. [Dimensions](#5-dimensions)
6. [Preliminary results](#6-preliminary-results)
7. [Scope and BEOL compatibility](#7-scope-and-beol-compatibility)
8. [Assumptions, risks and limitations](#8-assumptions-risks-and-limitations)
9. [Sources and credits](#9-sources-and-credits)

---

## 0. Relationship to CH-BT

QBT-R revises the [CH-BT](https://github.com/Rverseking/CH-BT) model, which defines a coaxial CNT@h-BN core-shell interconnect. QBT-R keeps the quasi-ballistic idea and changes the material stack and contact scheme for BEOL CMOS compatibility.

```
QBT-R/
├── CNT-hBN/                 Original-style model (CH-BT concept, revised)
├── CMOS-Compatible/
│   └── MoGraphite-aBN/      MAIN VARIANT: Mo-contacted MLG @ a-BN
├── QBT-Details.md           This file
├── LICENSE                  CERN-OHL-S-2.0
└── README.md
```

## 1. Field and target bottleneck

At sub-2nm nodes (20 Å class), wire cross-sections fall below the bulk electron mean free path (MFP) of Cu (about 39-40 nm). Boundary scattering raises resistance, Cu barrier/liner stacks cannot shrink below ~2-3 nm, and localized Joule heating grows. QBT-R targets this with a low-scattering multilayer graphene core, a confining a-BN shell, and Mo contacts.

## 2. Main variant: MoGraphite@a-BN

| Part | Description |
|---|---|
| **Body** | Multilayer graphene (MLG, graphite-like), ~25 layers at 0.335 nm spacing, 8.4 × 8.4 nm cross-section, basal planes parallel to current. Carries current quasi-ballistically. |
| **Contacts** | Molybdenum end-contacts and vias, intended to reach **all** layers. This addresses the main weakness of a bare graphite wire. |
| **Shell** | Amorphous boron nitride (a-BN), 4.8 nm modeled (about 3 nm is enough as a Cu-diffusion barrier in the literature). Wide-bandgap and non-conducting; confines carriers to the core. |
| **Why Mo** | A barrier-less alternative BEOL metal (bulk ρ 5.3 µΩ·cm, MFP 11.2 nm). Used as a **contact material only**: its short MFP makes it diffusive as a wire, which is not QBT. |

> a-BN is not a crystalline layered lattice, so this stack is a coaxial core-shell, not an isomorphic one.

## 3. The two variants

| Variant | Regime | Role |
|---|---|---|
| **MoGraphite@a-BN** | Quasi-ballistic | **Main:** BEOL-oriented, Mo contacts |
| **CNT@h-BN** | Ballistic / quasi-ballistic | Original CH-BT concept |

## 4. Physical channel regime and mechanics

### 4.1 Landauer-Büttiker

Resistance is set by the number of open transverse modes M plus a scattering correction:

```
R = ( h / (2 e² M) ) · ( 1 + L / λ_eff )
```

h/2e² = 12.9 kΩ. When L ≪ λ_eff the wire is ballistic and R is the contact (quantum) resistance. As L grows the wire becomes ohmic.

### 4.2 MLG

Modes per layer M = 2·W·k_F / π, with k_F = √(π·n) and n the carrier density per layer. Layers conduct in parallel if all are contacted. **n is the key unknown:** undoped graphite has very low density, so intercalation or gating is required.

### 4.3 Contact term

The Mo contact scheme sets how many layers (k of ~25) actually carry current. R scales roughly as 1/k. With k = 25 the wire reaches the ideal all-layer case; with k = 5 it is about 5× worse. A per-layer Mo-graphene contact resistance has **not** been modeled (no sourced value); it is an open design target.

### 4.4 CNT (original)

Per-wall channels N(d) = max(2/3, a·T·d + b) with a = 3.87e-4, b = 0.2 (Naeemi-Meindl style fit, to be verified). λ_eff = 1000 × wall diameter, with a 4.2 nm inner diameter (7 walls) assumed.

## 5. Dimensions

| Variant | Core | Shell | Footprint |
|---|---|---|---|
| MoGraphite@a-BN | 8.4 × 8.4 nm MLG | 4.8 nm a-BN | 18 × 18 nm (about 14 nm with a 3 nm shell) |
| CNT@h-BN | 8.4 nm MWCNT | 4.8 nm h-BN | 18 nm (CH-BT primary embodiment) |

Pitch context: roadmap metal pitch ~23 nm (2024/25) falling to ~12 nm (2035). The MoGraphite footprint fits ~20 nm pitch.

## 6. Preliminary results

300 K, ideal contacts unless stated.

### 6.1 MoGraphite@a-BN

MLG body, k = 25 layers contacted, n = 1e13 cm⁻². Contact floor ~170 Ω (M ≈ 75).

| Length | λ = 100 nm | λ = 1 µm |
|---|---|---|
| 10 nm | 189 Ω | 174 Ω |
| 100 nm | 344 Ω | 189 Ω |
| 1 µm | 1.9 kΩ | 344 Ω |
| 10 µm | 17.4 kΩ | 1.9 kΩ |

Doping sensitivity (L = 100 nm, λ = 100 nm):

| n (cm⁻²) | R |
|---|---|
| 1e12 | 1.09 kΩ |
| 1e13 | 344 Ω |
| 5e13 | 154 Ω |

If contacts reach only 5 layers, R is about 5× the values above.

### 6.2 CNT@h-BN

8.4 nm core, 4.2 nm inner diameter, 7 walls.

| Length | All walls conduct | Outer wall only |
|---|---|---|
| 10 nm | 1.97 kΩ | 11.0 kΩ |
| 1 µm | 2.27 kΩ | 12.3 kΩ |
| 10 µm | 5.0 kΩ | 24.1 kΩ |

### 6.3 Cu reference

10 × 20 nm wire, 1.5 nm barrier, 105 °C, ρ assumed 10-20 µΩ·cm.

| Length | R |
|---|---|
| 50 nm | 39-77 Ω |
| 1 µm | 0.77-1.5 kΩ |
| 10 µm | 7.7-15.4 kΩ |

The QBT wire beats Cu at 1-10 µm only with λ near 1 µm and all layers contacted. Below ~100 nm Cu is as good or better.

## 7. Scope and BEOL compatibility

- **Wire statistics:** the average wire is ~3.5-5 gate pitches in stochastic models (roughly 1-5 µm on a modern chip, estimate); the maximum is on the order of the die edge (~10-25 mm, estimate). QBT-R targets **local and lower-intermediate layers** (about 100 nm to a few µm), not mm-scale global lines.
- **Thermal budget:** the BEOL limit is ~400 °C. a-BN is reported grown at ~350-400 °C and blocks Cu diffusion at 3-7 nm, but crystallization at high temperature may complicate integration.
- **MLG growth:** high-quality graphene growth typically needs far higher temperature (about 1000 °C, from memory), so low-temperature MLG deposition is a major open challenge.
- *Process budget, deposition method, via scheme: to be specified.*

## 8. Assumptions, risks and limitations

- The main variant requires **all** of: (1) Mo contacts reaching all ~25 layers at low resistance (**unverified**), (2) doping of ~1e13 cm⁻² per layer surviving BEOL, (3) edge quality preserving a long MFP in an ~8 nm ribbon.
- a-BN has defects and disorder; confinement and specularity may be weaker than for crystalline h-BN. The effect on MFP is not modeled.
- λ values for MLG (0.1-1 µm) are assumed, not sourced.
- Cu reference resistivity is an assumption, not sourced.
- Theoretical model; no experimental validation.

## 9. Sources and credits

Based on CH-BT by [Rverseking](https://github.com/Rverseking/CH-BT). Released under CERN-OHL-S-2.0.

- [Extending Copper Interconnects to 2nm](https://semiengineering.com/extending-copper-interconnects-to-2nm), Semiconductor Engineering
- [Alternative interconnect metals](https://arxiv.org/html/2406.09106v2), imec tutorial
- [a-BN as an ultrathin Cu diffusion barrier](https://arxiv.org/html/2402.01251v4)
- [Wire-length estimation in stochastic wiring distribution](https://arxiv.org/pdf/1502.05931)
