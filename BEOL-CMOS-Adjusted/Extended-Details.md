# MoGraphite@a-BN: Extended Details

Mo-contacted multilayer graphene (MLG) with an amorphous boron nitride (a-BN) shell. This is the main QBT-R variant. See [QBT-Details.md](../../QBT-Details.md) for the overview.

> **Status:** Theoretical and preliminary. Not experimentally validated. Parameters marked *assumed* are not sourced.

## 1. Structure

| Part | Spec | Role |
|---|---|---|
| Body | MLG, ~25 layers at 0.335 nm, 8.4 × 8.4 nm, basal planes parallel to current | Quasi-ballistic conductor |
| Contacts | Mo end-contacts and vias, intended to reach **all** layers | Inject into every layer (the main design risk) |
| Shell | a-BN, 4.8 nm modeled (3 nm may suffice as a Cu barrier) | Confinement, passivation, diffusion barrier |

Footprint is 18 × 18 nm (about 14 nm with a 3 nm shell). It fits the ~20 nm metal pitch used today.

## 2. Model

Landauer-Büttiker with a scattering correction, for k contacted layers:

```
R = ( h / (2 e² · M_layer) ) · ( 1 + L / λ_eff ) / k
M_layer = 2 · W · k_F / π,   k_F = √(π · n)
```

- h/2e² = 12.9 kΩ, W = 8.4 nm, n = carrier density per layer.
- At n = 1e13 cm⁻², M_layer ≈ 3.0, so 25 layers give M ≈ 75 and a contact floor of about 172 Ω.
- λ_eff is *assumed* (100 nm edge-limited, up to 1 µm). It is not derived from a scattering model yet.

**Splitting the resistance.** The 1 term is the contact (quantum) part. The L/λ term is the wire-body part, which is where distributed Joule heating happens. In the Landauer picture the contact part dissipates in the contacts, so a longer λ moves heat out of the wire body. The share of body resistance is (L/λ)/(1 + L/λ):

| L / λ | Body share of R |
|---|---|
| 0.1 | 9% |
| 1 | 50% |
| 10 | 91% |

## 3. Sweeps (300 K, n = 1e13 cm⁻² unless stated)

### 3.1 Contacted layers k (of 25), the key risk

| k | L=100 nm, λ=100 nm | L=100 nm, λ=1 µm | L=1 µm, λ=1 µm |
|---|---|---|---|
| 1 | 8.6 kΩ | 4.7 kΩ | 8.6 kΩ |
| 3 | 2.9 kΩ | 1.6 kΩ | 2.9 kΩ |
| 5 | 1.7 kΩ | 947 Ω | 1.7 kΩ |
| 10 | 861 Ω | 474 Ω | 861 Ω |
| 15 | 574 Ω | 316 Ω | 574 Ω |
| 25 | 344 Ω | 189 Ω | 344 Ω |

R scales as 1/k. The design target is k = 25.

### 3.2 Core thickness (all layers contacted, W = 8.4 nm)

| Thickness | Layers | Floor | R (100 nm, λ=100 nm) | R (1 µm, λ=1 µm) | Footprint (w × h) |
|---|---|---|---|---|---|
| 3.0 nm | 9 | 478 Ω | 957 Ω | 957 Ω | 18.0 × 12.6 nm |
| 5.0 nm | 15 | 287 Ω | 574 Ω | 574 Ω | 18.0 × 14.6 nm |
| 8.4 nm | 25 | 172 Ω | 344 Ω | 344 Ω | 18.0 × 18.0 nm |
| 12 nm | 36 | 120 Ω | 239 Ω | 239 Ω | 18.0 × 21.6 nm |
| 15 nm | 45 | 96 Ω | 191 Ω | 191 Ω | 18.0 × 24.6 nm |

More layers lower R but make the wire taller. Wire height in practice is set by the metal layer, not by the model.

### 3.3 Doping (L = 100 nm, λ = 100 nm)

| n (cm⁻²) | k = 25 | k = 5 |
|---|---|---|
| 1e12 | 1.09 kΩ | 5.4 kΩ |
| 3e12 | 629 Ω | 3.1 kΩ |
| 1e13 | 344 Ω | 1.7 kΩ |
| 3e13 | 199 Ω | 994 Ω |
| 5e13 | 154 Ω | 770 Ω |

Undoped graphite has very low carrier density, so intercalation or gating is required. Whether that survives BEOL processing is unknown.

## 4. Versus Cu

At 1-10 µm with k = 25 and λ near 1 µm, the model gives ~344 Ω to ~1.9 kΩ, against 0.77-15 kΩ for a 10 × 20 nm Cu reference (ρ assumed 10-20 µΩ·cm). Below ~100 nm, Cu is as good or better. With k = 5 the advantage disappears.

## 5. Integration and BEOL notes

- **Thermal budget:** ~400 °C. a-BN is reported grown at ~350-400 °C and blocks Cu diffusion at 3-7 nm, but crystallization at higher temperature may complicate integration.
- **MLG growth:** high-quality graphene typically needs far higher temperature (about 1000 °C, from memory), so low-temperature deposition is a major open challenge.
- **Contacts:** whether Mo can make low-resistance edge contacts to every layer is **unverified**. No per-layer contact resistance is modeled because there is no sourced value.
- **Edges:** at ~8 nm width, edge roughness may pull λ toward the 100 nm case. Narrow ribbons can also open a bandgap, so doping must keep the Fermi level well above it.

## 6. Validation plan (suggested)

1. Measure Mo-to-MLG contact resistance on transmission-line (TLM) test structures, as a function of contacted layers.
2. Measure R vs. length at several lengths to extract λ_eff and separate the contact term from the body term.
3. Characterize a-BN: deposition temperature, thickness uniformity, defect density, and effect on λ_eff.
4. Test doping stability through a representative BEOL thermal cycle.

## 7. Limitations

- Ideal-contact numbers are best cases. Real contacts will raise R.
- λ_eff for MLG, doping n, and the Cu reference resistivity are assumptions.
- Interlayer coupling, grain boundaries, edge states, and a-BN's effect on scattering are not modeled.
- No experimental validation.
