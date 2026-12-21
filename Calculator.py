#!/usr/bin/env python3
"""
QBT-R theoretical calculator
============================
Pick a layout, enter dimensions, get quasi-ballistic (Landauer-Buttiker)
resistance, contact/body split, effective resistivity, Joule heating and a
Cu reference. Standard library only.

Layouts
  1) MoGraphite@a-BN : Mo-contacted multilayer graphene core, a-BN shell (main)
  2) CNT@h-BN        : multi-walled carbon nanotube core, h-BN shell (CH-BT)

Core formula (per conducting channel set):
    R = ( h / (2 e^2 M) ) * ( 1 + L / lambda_eff )
        = R_contact + R_body,   R_contact = h/(2 e^2 M),  R_body = R_contact*L/lambda

Run with no arguments for interactive prompts, or use flags (see --help).
All results are THEORETICAL estimates under the assumptions printed in the report.
"""
import argparse
import math
import sys

# ---- Physical constants (SI, CODATA 2018 exact values) ---------------------
h = 6.62607015e-34          # Planck constant, J s
e = 1.602176634e-19         # elementary charge, C
kB = 1.380649e-23           # Boltzmann constant, J/K
hbar = h / (2 * math.pi)    # reduced Planck constant
G0 = 2 * e**2 / h           # conductance quantum (spin-degenerate), S
R0 = 1 / G0                 # h / 2e^2, ohm (~12.9 kOhm)

LAYER_SPACING_NM = 0.335    # graphite interlayer spacing
WALL_SPACING_NM = 0.34      # MWCNT wall spacing
CNT_A, CNT_B = 3.87e-4, 0.2  # channel fit N(d)=max(2/3, a*T*d + b) (to be verified)
CNT_LAMBDA_FACTOR = 1000.0   # lambda_eff = factor * wall diameter (assumed)


def fmt_ohm(r):
    if r >= 1e6:
        return f"{r/1e6:.3g} MOhm"
    if r >= 1e3:
        return f"{r/1e3:.3g} kOhm"
    return f"{r:.3g} Ohm"


def regime(L, lam):
    x = L / lam
    if x < 0.1:
        return "ballistic (L << lambda)"
    if x <= 10:
        return "quasi-ballistic (L ~ lambda)"
    return "diffusive / ohmic (L >> lambda)"


# ---- Layout models ----------------------------------------------------------
def model_mographite(p, L):
    layers = max(1, round(p["thickness"] / LAYER_SPACING_NM))
    k = layers if p["contacted"] is None else max(1, min(int(p["contacted"]), layers))
    kF = math.sqrt(math.pi * p["n"] * 1e-14)          # nm^-1  (1 cm^-2 = 1e-14 nm^-2)
    m_layer = 2 * p["width"] * kF / math.pi            # modes per layer
    lam = p["lam"] * (300.0 / p["T"] if p["scale_lam"] else 1.0)
    M = m_layer * k
    r_contact = R0 / M
    r_body = r_contact * L / lam
    s = p["shell"]
    return dict(
        name="MoGraphite@a-BN", layers=layers, contacted=k, kF=kF, M_layer=m_layer,
        M=M, lam=lam, r_contact=r_contact, r_body=r_body,
        area_core=p["width"] * p["thickness"],
        area_foot=(p["width"] + 2 * s) * (p["thickness"] + 2 * s),
        footprint=f'{p["width"] + 2*s:.1f} x {p["thickness"] + 2*s:.1f} nm',
        notes=[f"{layers} graphene layers, {k} contacted (R scales ~1/k)",
               f"k_F = sqrt(pi n) = {kF:.3f} nm^-1, modes/layer = {m_layer:.2f}",
               "lambda_eff and doping n are ASSUMED inputs, not derived"],
    )


def cnt_channels(d, T):
    return max(2 / 3, CNT_A * T * d + CNT_B)


def model_cnt(p, L):
    do, di = p["outer"], p["inner"]
    n_walls = int(round((do - di) / (2 * WALL_SPACING_NM))) + 1
    walls = [do - 2 * WALL_SPACING_NM * i for i in range(n_walls)]
    if p["outer_only"]:
        walls = walls[:1]
    scale = 300.0 / p["T"] if p["scale_lam"] else 1.0
    g_total, m_total = 0.0, 0.0
    for d in walls:
        n_ch = cnt_channels(d, p["T"])
        lam_d = CNT_LAMBDA_FACTOR * d * scale
        g_total += (n_ch * G0) / (1 + L / lam_d)
        m_total += n_ch
    r_total = 1 / g_total
    r_contact = R0 / m_total
    lam_eff = L / max((r_total / r_contact) - 1, 1e-12) if L > 0 else float("inf")
    s = p["shell"]
    return dict(
        name="CNT@h-BN", layers=len(walls), contacted=len(walls), M=m_total,
        lam=lam_eff, r_contact=r_contact, r_body=r_total - r_contact,
        area_core=math.pi * do**2 / 4, area_foot=math.pi * (do + 2 * s) ** 2 / 4,
        footprint=f"{do + 2*s:.1f} nm diameter",
        notes=[f"{len(walls)} wall(s) conducting in parallel "
               f"({'outer wall only' if p['outer_only'] else 'all walls contacted'})",
               f"channels/wall = max(2/3, {CNT_A}*T*d + {CNT_B}); lambda = {CNT_LAMBDA_FACTOR:.0f} x d",
               "channel fit and lambda factor are ASSUMED, to be verified"],
    )


def cu_reference(L, w, hgt, barrier, rho_uohm_cm):
    area_nm2 = (w - 2 * barrier) * (hgt - barrier)
    if area_nm2 <= 0:
        return None
    return rho_uohm_cm * 1e-8 * (L * 1e-9) / (area_nm2 * 1e-18)


def compute(layout, p, L):
    r = model_mographite(p, L) if layout == "mographite" else model_cnt(p, L)
    r["R"] = r["r_contact"] + r["r_body"]
    return r


# ---- Reporting --------------------------------------------------------------
def report(layout, p, L, cu, current_uA):
    r = compute(layout, p, L)
    R = r["R"]
    rho_core = R * r["area_core"] * 1e-18 / (L * 1e-9) * 1e8 if L > 0 else float("nan")  # uOhm.cm
    rho_foot = R * r["area_foot"] * 1e-18 / (L * 1e-9) * 1e8 if L > 0 else float("nan")
    print("=" * 66)
    print(f" {r['name']}   L = {L:g} nm   T = {p['T']:g} K")
    print("=" * 66)
    print("Constants: h = %.8e J s | e = %.9e C | kB = %.6e J/K" % (h, e, kB))
    print("           hbar = %.6e J s | G0 = 2e^2/h = %.4e S | h/2e^2 = %.1f Ohm" % (hbar, G0, R0))
    print("-" * 66)
    print(f"Open modes M (effective)   : {r['M']:.2f}")
    print(f"lambda_eff                 : {r['lam']:.4g} nm  ->  {regime(L, r['lam'])}")
    print(f"R_contact = h/(2e^2 M)     : {fmt_ohm(r['r_contact'])}")
    print(f"R_body = R_contact*L/lambda: {fmt_ohm(r['r_body'])}")
    print(f"R_total                    : {fmt_ohm(R)}   (G = {1/R:.4g} S = {R0/R:.3g} G0)")
    print(f"Body share of R            : {100*r['r_body']/R:.1f} %")
    print(f"Footprint                  : {r['footprint']}")
    print(f"Effective rho (core area)  : {rho_core:.4g} uOhm.cm")
    print(f"Effective rho (footprint)  : {rho_foot:.4g} uOhm.cm")
    if cu:
        rcu = cu_reference(L, *cu)
        if rcu:
            print(f"Cu reference ({cu[0]:g}x{cu[1]:g} nm, {cu[2]:g} nm barrier, rho={cu[3]:g} uOhm.cm): "
                  f"{fmt_ohm(rcu)}  ->  QBT/Cu = {R/rcu:.2f}x")
    if current_uA:
        I = current_uA * 1e-6
        j = I / (r["area_core"] * 1e-14) / 1e6  # MA/cm^2
        print("-" * 66)
        print(f"At I = {current_uA:g} uA: V = {I*R*1e3:.4g} mV | J(core) = {j:.3g} MA/cm^2")
        print(f"  P_total = {I**2*R*1e9:.4g} nW")
        print(f"  P_contact = {I**2*r['r_contact']*1e9:.4g} nW (dissipated at contacts)")
        print(f"  P_body    = {I**2*r['r_body']*1e9:.4g} nW (dissipated along the wire)")
        print("  (Landauer picture: contact part heats the contacts/reservoirs;")
        print("   only the body part is distributed Joule heating in the wire.)")
    print("-" * 66)
    for n in r["notes"]:
        print(" * " + n)
    print(" * Theoretical, unvalidated; ideal contacts unless 'contacted' < layers.")
    print()


def sweep(layout, p, lengths, cu):
    head = f"{'L (nm)':>10} | {'R_total':>12} | {'R_contact':>11} | {'body %':>7} | {'lambda regime':<32}"
    if cu:
        head += f" | {'Cu ref':>10} | {'QBT/Cu':>7}"
    print(head)
    print("-" * len(head))
    for L in lengths:
        r = compute(layout, p, L)
        line = (f"{L:>10g} | {fmt_ohm(r['R']):>12} | {fmt_ohm(r['r_contact']):>11} | "
                f"{100*r['r_body']/r['R']:>6.1f}% | {regime(L, r['lam']):<32}")
        if cu:
            rcu = cu_reference(L, *cu)
            line += f" | {fmt_ohm(rcu):>10} | {r['R']/rcu:>6.2f}x" if rcu else ""
        print(line)
    print()


# ---- Input handling ---------------------------------------------------------
def ask(label, default, cast=float):
    try:
        raw = input(f"{label} [{default}]: ").strip()
    except EOFError:
        raw = ""
    return default if raw == "" else cast(raw)


def yes(label, default=False):
    try:
        raw = input(f"{label} [{'y' if default else 'n'}]: ").strip().lower()
    except EOFError:
        raw = ""
    return default if raw == "" else raw.startswith("y")


def interactive():
    print("QBT-R theoretical calculator\n  1) MoGraphite@a-BN (main)\n  2) CNT@h-BN (CH-BT)")
    layout = {"1": "mographite", "2": "cnt"}.get(ask("Layout", "1", str), "mographite")
    p = dict(T=ask("Temperature T (K)", 300.0), scale_lam=yes("Scale lambda ~ 1/T (phonon-limited)?", False),
             shell=ask("Shell thickness (nm)", 4.8))
    if layout == "mographite":
        p.update(width=ask("Core width W (nm)", 8.4), thickness=ask("Core thickness (nm)", 8.4),
                 n=ask("Carrier density per layer n (cm^-2)", 1e13),
                 lam=ask("lambda_eff at 300 K (nm)", 100.0))
        c = ask("Contacted layers (0 = all)", 0, int)
        p["contacted"] = None if c == 0 else c
    else:
        p.update(outer=ask("Outer diameter (nm)", 8.4))
        p["inner"] = ask("Inner diameter (nm)", p["outer"] / 2)
        p["outer_only"] = yes("Contact outer wall only?", False)
    L = ask("Length L (nm)", 100.0)
    cur = ask("Current for heating estimate (uA, 0 = skip)", 1.0)
    cu = (10.0, 20.0, 1.5, 15.0) if yes("Include Cu reference (10x20 nm, 1.5 nm barrier)?", True) else None
    return layout, p, L, cu, cur, None


def parse():
    ap = argparse.ArgumentParser(description="QBT-R theoretical interconnect calculator")
    ap.add_argument("--layout", choices=["mographite", "cnt"], help="omit for interactive mode")
    ap.add_argument("-L", "--length", type=float, default=100.0, help="segment length, nm")
    ap.add_argument("--lengths", type=str, help="comma list of lengths (nm) for a sweep table")
    ap.add_argument("-T", type=float, default=300.0, help="temperature, K")
    ap.add_argument("--scale-lam", action="store_true", help="scale lambda ~ 300/T")
    ap.add_argument("--shell", type=float, default=4.8, help="shell thickness, nm")
    ap.add_argument("--current", type=float, default=0.0, help="current in uA for heating estimate")
    ap.add_argument("--cu", action="store_true", help="include Cu reference")
    ap.add_argument("--cu-dims", type=float, nargs=3, default=[10, 20, 1.5], metavar=("W", "H", "BARRIER"))
    ap.add_argument("--cu-rho", type=float, default=15.0, help="Cu effective rho, uOhm.cm (assumed)")
    g = ap.add_argument_group("MoGraphite@a-BN")
    g.add_argument("--width", type=float, default=8.4)
    g.add_argument("--thickness", type=float, default=8.4)
    g.add_argument("-n", type=float, default=1e13, help="carrier density per layer, cm^-2")
    g.add_argument("--lam", type=float, default=100.0, help="lambda_eff at 300 K, nm (assumed)")
    g.add_argument("--contacted", type=int, default=None, help="contacted layers (default: all)")
    c = ap.add_argument_group("CNT@h-BN")
    c.add_argument("--outer", type=float, default=8.4)
    c.add_argument("--inner", type=float, default=None, help="default: outer/2")
    c.add_argument("--outer-only", action="store_true", help="contact only the outer wall")
    return ap.parse_args()


def main():
    if len(sys.argv) == 1:
        layout, p, L, cu, cur, lengths = interactive()
    else:
        a = parse()
        if not a.layout:
            sys.exit("Pass --layout mographite|cnt (or run with no arguments for interactive mode).")
        layout, L, cur = a.layout, a.length, a.current
        p = dict(T=a.T, scale_lam=a.scale_lam, shell=a.shell, width=a.width, thickness=a.thickness,
                 n=a.n, lam=a.lam, contacted=a.contacted, outer=a.outer,
                 inner=a.inner if a.inner is not None else a.outer / 2, outer_only=a.outer_only)
        cu = (*a.cu_dims, a.cu_rho) if a.cu else None
        lengths = [float(x) for x in a.lengths.split(",")] if a.lengths else None
    if layout == "cnt" and not (0 < p["inner"] <= p["outer"]):
        sys.exit("Inner diameter must be > 0 and <= outer diameter.")
    if L <= 0 or p["T"] <= 0:
        sys.exit("Length and temperature must be positive.")
    report(layout, p, L, cu, cur)
    if lengths:
        sweep(layout, p, lengths, cu)


if __name__ == "__main__":
    main()
