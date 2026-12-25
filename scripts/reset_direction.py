"""
MIZAN :: condenser-water reset and the scaling ceiling
======================================================
POST HOC. This analysis was made after the registered work, on the unchanged
v1.2.1 engine. It was NOT pre-registered, it scores no gate and it changes no
verdict. Read docs/reset_direction.md for what it does and does not show.

Amorphous silica is limited at the cold basin and calcite at the hot condenser
tube skin, so lowering the condenser-water temperature moves the two limits in
opposite directions. This script computes the size of both effects, the
conditions under which a fixed Langelier index crosses the silica ceiling, and
how far the answers depend on constants the engine is known to get slightly
wrong.

Sign convention: every "per_K_colder" value is the change in permitted cycles
for one kelvin of COLDER basin, in percent. Negative means fewer cycles.

Reads   results/margin_sensitivity/*.json, results/silica_res.csv,
        data/reference/phreeqc_benchmark_20260917/comparison.csv
Writes  results/reset_direction.json
Run     python scripts/reset_direction.py        (no network, no weather data)
"""
from __future__ import annotations

import copy
import csv
import json
import math
import pathlib
import sys

from scipy.optimize import brentq

ROOT = pathlib.Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
sys.path.insert(0, str(ROOT / "src"))

import chemistry as chem            # noqa: E402
import incumbent_gap as ig          # noqa: E402

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, OSError):   # pragma: no cover - non-reconfigurable
    pass

DHAHRAN = chem.ARAMCO_FIELD_VALIDATED          # silica 26.8 mg/L is ASSUMED
RIYADH = chem.ARAMCO_RIYADH_REFINERY_TSE       # silica 8 mg/L is measured
WATERS = {"Dhahran": DHAHRAN, "Riyadh": RIYADH}
MG_PER_MOL = 60084.0
SWING_K = ig.DIURNAL_AMPLITUDE_K               # half-amplitude, 5 K
T_BASIN = [15, 18, 20, 22, 24, 26, 28, 30, 32, 34]
PH = (7.5, 7.8, 8.0, 8.25)
LO_T, HI_T = 20, 32                            # the pair the slopes are quoted on
SILICA = "SI_silica_am"
RETURN_MINUS_BASIN_K = 5.8                     # the five conditions average 5.84; moves a crossing by 0.1 K
SKIN_OFFSETS_K = (8.85, 13.3, 18.0)           # clean tube (5.80 + 3.05), as used, high fouling


# --- solubility laws -------------------------------------------------------

def s_engine(T_c):
    """Engine law: phreeqc.dat log K with dH 3.59 kcal/mol, mg/L as SiO2."""
    return 10 ** chem.log_k_silica_am(T_c) * MG_PER_MOL


def s_phreeqc390(T_c):
    """The same law with the 3.34 kcal/mol that phreeqc.dat 3.9.0 ships."""
    return 10 ** chem._vant_hoff(-2.71, 3.34, T_c) * MG_PER_MOL


def s_gunnarsson(T_c):
    """Gunnarsson & Arnorsson (2000), Geochim. Cosmochim. Acta 64:2295-2307."""
    T = T_c + 273.15
    return 10 ** (-8.476 - 485.24 / T - 2.268e-6 * T * T + 3.068 * math.log10(T)) * MG_PER_MOL


LAWS = {"engine (3.59 kcal/mol)": s_engine,
        "phreeqc.dat 3.9.0 (3.34 kcal/mol)": s_phreeqc390,
        "Gunnarsson & Arnorsson 2000": s_gunnarsson}


def dlns_dt(f, T_c, h=0.05):
    return (math.log(f(T_c + h)) - math.log(f(T_c - h))) / (2 * h)


def per_k_colder(c_cold, c_warm, dT):
    return 100.0 * math.log(c_cold / c_warm) / dT


# --- parts -----------------------------------------------------------------

def reference_offsets():
    conds, _ = ig.reference_conditions()
    skin = [c["T_skin"] - c["T_basin"] for c in conds]
    ret = [c["T_return"] - c["T_basin"] for c in conds]
    return conds, sum(skin) / len(skin), sum(ret) / len(ret), skin


def ceiling(water, T, pH, offset):
    r = ig.mizan_ceiling(water, T + offset, T, pH=pH, report=False)
    return r["cycles"], r["binding"]


def ceiling_map(offset):
    out = {}
    for name, w in WATERS.items():
        for pH in PH:
            pts = [ceiling(w, T, pH, offset) for T in T_BASIN]
            row = {"cycles": [c for c, _ in pts], "binding": [b for _, b in pts]}
            i, j = T_BASIN.index(LO_T), T_BASIN.index(HI_T)
            row["per_K_colder_pct_20_to_32C"] = per_k_colder(pts[i][0], pts[j][0], HI_T - LO_T)
            out[f"{name} pH {pH}"] = row
    return out


def crossover_silica(offset):
    """Makeup silica above which silica, not another mineral, sets the ceiling."""
    out = {}
    for name, w in WATERS.items():
        bare = copy.copy(w)
        bare.SiO2 = 1e-6 * w.SiO2
        for pH in PH:
            rows = []
            for T in T_BASIN:
                c, b = ceiling(bare, T, pH, offset)
                rows.append({"T_basin_C": T, "silica_mg_L": s_engine(T - SWING_K) / c,
                             "ceiling_without_silica": c, "binding_without_silica": b})
            out[f"{name} pH {pH}"] = rows
    return out


def switch_temperature(offset):
    """Basin temperature below which the Riyadh water becomes silica-bound."""
    out = {}
    for pH in PH:
        lo, hi = float(T_BASIN[0]), float(T_BASIN[-1])
        ends = [ceiling(RIYADH, T, pH, offset)[1] == SILICA for T in (lo, hi)]
        if ends != [True, False]:
            out[str(pH)] = None
            continue
        for _ in range(14):
            mid = (lo + hi) / 2
            if ceiling(RIYADH, mid, pH, offset)[1] == SILICA:
                lo = mid
            else:
                hi = mid
        out[str(pH)] = {"T_basin_C": lo, "cycles": ceiling(RIYADH, lo, pH, offset)[0]}
    return out


def closed_form():
    """C = S(Tb - dT)/c_m, so d ln C/dT = g and d ln M/dT = -g/(C - 1)."""
    rows = []
    for T in (15, 20, 25, 30, 35):
        g = dlns_dt(s_engine, T - SWING_K)
        C = s_engine(T - SWING_K) / DHAHRAN.SiO2
        rows.append({"T_basin_C": T, "cycles": C, "makeup_per_K_colder_pct": 100 * g / (C - 1)})
    return rows


def fixed_index():
    lsi = lambda w, T, L: ig.p1_lsi_ceiling(w, T + RETURN_MINUS_BASIN_K, 7.8, L)
    out = {"cycles": {}, "crossing_with_margin_C": {}, "crossing_steady_limit_C": {},
           "crossing_LSI1.4_by_makeup_silica_C": {}}
    for name, w in WATERS.items():
        for L in (1.4, 2.0, 2.5):
            a, b = lsi(w, LO_T, L), lsi(w, HI_T, L)
            out["cycles"][f"{name} LSI {L}"] = {
                "20C": a, "32C": b, "per_K_colder_pct": per_k_colder(a, b, HI_T - LO_T)}

    def cross(L, silica, amp, hi=38.0):
        f = lambda T: lsi(DHAHRAN, T, L) - s_engine(T - amp) / silica
        a, b = f(5.0), f(hi)
        if a * b < 0:
            return brentq(f, 5.0, hi)
        return "index stays below the silica ceiling, 5-38 C" if b < 0 else \
               "index stays above the silica ceiling, 5-38 C"

    for L in (0.5, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0):
        out["crossing_with_margin_C"][str(L)] = cross(L, DHAHRAN.SiO2, SWING_K)
        out["crossing_steady_limit_C"][str(L)] = cross(L, DHAHRAN.SiO2, 0.0)
    for s in (15.0, 20.0, 26.8, 40.0):
        out["crossing_LSI1.4_by_makeup_silica_C"][str(s)] = cross(1.4, s, SWING_K)
    return out


def silica_law_sensitivity(conds):
    out = {"slope_per_K_pct": {}, "daily_margin_pct": {}}
    for T in (15, 20, 25, 30, 35):
        out["slope_per_K_pct"][str(T)] = {k: 100 * dlns_dt(f, T) for k, f in LAWS.items()}
        out["daily_margin_pct"][str(T)] = {k: 100 * (f(T) / f(T - SWING_K) - 1) for k, f in LAWS.items()}
    out["margin_cost_cycles_Dhahran"] = {
        c["name"]: (s_engine(c["T_basin"]) - s_engine(c["T_basin"] - SWING_K)) / DHAHRAN.SiO2 for c in conds}
    return out


def calcite_robustness(offset):
    """Does the calcite direction survive the engine's own calcite error?"""
    path = ROOT / "data" / "reference" / "phreeqc_benchmark_20260917" / "comparison.csv"
    with open(path, encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(fh) if r["mineral"] == "calcite"]
    groups = {}
    for r in rows:
        groups.setdefault((r["composition"], r["cycles"]), {})[float(r["T_C"])] = float(r["dSI"])
    drift = [(v[55.0] - v[35.0]) / 20.0 for v in groups.values() if 35.0 in v and 55.0 in v]
    lo, hi = min(drift), max(drift)

    def cyc(T, pH, off=offset, si=2.0):
        lim = dict(chem.limits_with_diurnal_margin(T, SWING_K))
        lim[next(k for k in lim if "calcite" in k)] = si
        return ig.ss.ceiling_with(RIYADH, T + off, T, limits=lim, pH=pH, lo=ig.LO, hi=ig.HI)

    slope = lambda pH, **k: per_k_colder(cyc(24, pH, **k)[0], cyc(32, pH, **k)[0], 8)
    out = {"offset_drift_35_to_55C_log_units_per_K": [lo, hi], "n_groups": len(drift), "by_pH": {}}
    for pH in (7.8, 8.0, 8.25):
        base = slope(pH)
        d_si = 0.1 / math.log(cyc(28, pH, si=2.05)[0] / cyc(28, pH, si=1.95)[0])
        out["by_pH"][str(pH)] = {
            "per_K_colder_pct_24_to_32C": base,
            "after_drift_pct": sorted([base - 100 * lo / d_si, base - 100 * hi / d_si]),
            "by_skin_offset_K": {str(o): slope(pH, off=o) for o in SKIN_OFFSETS_K},
            "binding_at_28C_by_calcite_limit": {str(s): cyc(28, pH, si=s)[1] for s in (1.0, 1.5, 2.0, 2.5)},
        }
    mirror = []
    for pH in (7.8, 8.0, 8.25):
        for T in (22, 26, 30, 34):
            a, ba = ceiling(RIYADH, T, pH, offset)
            b, bb = ceiling(RIYADH, T, pH, offset + SWING_K)
            mirror.append({"pH": pH, "T_basin_C": T, "cycles": a, "cycles_skin_5K_hotter": b,
                           "binding": [ba, bb], "loss_pct": 100 * (1 - b / a)})
    out["skin_5K_hotter"] = mirror
    return out


def daily_swing():
    """Last 48 h of the stored OpenModelica run (18 mg/L makeup silica; the
    saturation ratio does not depend on the makeup silica)."""
    with open(RESULTS / "silica_res.csv", encoding="utf-8") as fh:
        rows = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(fh)]
    end = rows[-1]["time"]
    win = [r for r in rows if r["time"] >= end - 48 * 3600]
    over = sum(b["time"] - a["time"] for a, b in zip(win, win[1:]) if b["c"] > b["S_sat"])
    return {"hours_over_limit_per_day": over / 3600 / 2,
            "peak_over_limit_pct": 100 * max(r["c"] / r["S_sat"] - 1 for r in win),
            "limit_mg_L": [min(r["S_sat"] for r in win), max(r["S_sat"] for r in win)],
            "concentration_mg_L": [min(r["c"] for r in win), max(r["c"] for r in win)]}


def fixed_silica_rule(limit=150.0):
    T = brentq(lambda x: s_engine(x) - limit, 5.0, 60.0)
    return {"rule_mg_L": limit, "exceeds_solubility_below_C": T,
            "solubility_mg_L": {str(t): s_engine(t) for t in (15, 25, 35)},
            "shortfall_at_15C_pct": 100 * (1 - s_engine(15.0) / limit)}


def published_tower():
    """US Patent 6,416,672 B1 (Midkiff, 2002): listed theoretical solubilities
    at 90, 75 and 60 F, about 90 mg/L makeup silica, 2.2 cycles, almost no
    silica deposit. The solubility comparison sets one calculation against
    another. The tower itself goes AGAINST the absolute level used here."""
    F = (90, 75, 60)
    listed = (213.0, 181.0, 147.0)
    T = [(f - 32) / 1.8 for f in F]
    ours = [s_engine(t) for t in T]
    sl = lambda v: [100 * math.log(v[i] / v[i + 1]) / (T[i] - T[i + 1]) for i in (0, 1)]
    circ = 2.2 * 90.0
    return {"T_C": T, "patent_mg_L": listed, "engine_mg_L": ours,
            "patent_slope_pct_per_K": sl(listed), "engine_slope_pct_per_K": sl(ours),
            "circulating_silica_mg_L": circ, "ratio_to_engine_solubility_at_75F": circ / ours[1]}


def stored_optimiser():
    """The margin-sensitivity runs already in the archive, read two ways."""
    R = RESULTS / "margin_sensitivity"
    load = lambda n: json.loads((R / n).read_text(encoding="utf-8"))["results"]
    rows = []

    def add(run, label, T, c, margin):
        cf = s_engine(T - (SWING_K if margin else 0.0)) / DHAHRAN.SiO2
        rows.append({"run": run, "case": label, "T_basin_C": T, "margin": margin, "cycles": c,
                     "closed_form": cf, "match": abs(math.floor(cf * 10 + 1e-9) / 10 - c) < 1e-6})

    for part in ("annual", "w1"):
        for b in load(f"margin_{part}.json")["bins"]:
            add(part, f"bin {b['bin']}", b["opt_T_basin_C"], b["opt_cycles"], True)
    for v in ("margin", "nomargin"):
        for c in load(f"{v}_gates.json")["V5"]["conditions"]:
            add(f"design conditions, {v}", c["condition"], c["opt_T_basin_C"], c["opt_cycles"], v == "margin")

    split = {}
    bins = load("margin_annual.json")["bins"]
    for name, sel in (("inside", True), ("outside", False), ("year", None)):
        base = opt = mix = 0.0
        for b in bins:
            if sel is not None and b["inside_validated_envelope"] != sel:
                continue
            h, C = b["hours"], b["opt_cycles"]
            base += h * b["base_makeup_m3_h"]
            opt += h * b["opt_makeup_m3_h"]
            mix += h * b["opt_makeup_m3_h"] * (C - 1) / C * 4.0 / 3.0   # same evaporation, 4.0 cycles
        split[name] = {"makeup_change_pct": 100 * (opt / base - 1),
                       "from_evaporation_pct": 100 * (mix / base - 1),
                       "from_cycles_pct": 100 * (opt - mix) / base}
    return {"note": "Both sides use the same solubility law, so the match is a consistency check, "
                    "not a validation.",
            "matches": sum(r["match"] for r in rows), "of": len(rows), "cases": rows,
            "makeup_split": split}


def run():
    conds, offset, ret_offset, spread = reference_offsets()
    return {
        "status": "POST HOC, NOT PRE-REGISTERED. Scores no gate and changes no verdict.",
        "engine": "v1.2.1, unchanged",
        "assumptions": {
            "skin_minus_basin_K": offset, "skin_minus_basin_range_K": [min(spread), max(spread)],
            "return_minus_basin_K": RETURN_MINUS_BASIN_K, "return_minus_basin_mean_of_conditions_K": ret_offset, "daily_half_swing_K": SWING_K,
            "makeup_silica_mg_L": {"Dhahran (assumed)": DHAHRAN.SiO2, "Riyadh (measured)": RIYADH.SiO2},
            "limits": "inhibited programme, SI_calcite <= 2.0; calcium phosphate reported, not imposed"},
        "T_basin_C": T_BASIN,
        "ceiling": ceiling_map(offset),
        "crossover_makeup_silica": crossover_silica(offset),
        "Riyadh_silica_bound_below": switch_temperature(offset),
        "closed_form_Dhahran": closed_form(),
        "fixed_langelier_index_pH7.8": fixed_index(),
        "silica_law_sensitivity": silica_law_sensitivity(conds),
        "calcite_robustness_Riyadh": calcite_robustness(offset),
        "daily_swing": daily_swing(),
        "fixed_silica_rule": fixed_silica_rule(),
        "published_tower": published_tower(),
        "stored_optimiser": stored_optimiser(),
    }


def report(o):
    print(o["status"])
    print(f"skin - basin {o['assumptions']['skin_minus_basin_K']:.2f} K, daily half-swing {SWING_K} K\n")
    print("ceiling, cycles at 20 / 32 C basin, change per K colder, binding mineral at 20 / 32 C")
    i, j = T_BASIN.index(LO_T), T_BASIN.index(HI_T)
    for k, r in o["ceiling"].items():
        print(f"  {k:16s} {r['cycles'][i]:6.2f} / {r['cycles'][j]:5.2f}  {r['per_K_colder_pct_20_to_32C']:+.2f} %  "
              f"{r['binding'][i]} / {r['binding'][j]}")
    print("\nRiyadh turns silica-bound below:",
          {k: v and round(v["T_basin_C"], 1) for k, v in o["Riyadh_silica_bound_below"].items()})
    for k in ("Riyadh pH 7.8", "Riyadh pH 8.25"):
        print(f"silica takes over above, {k}:",
              {r["T_basin_C"]: round(r["silica_mg_L"], 1) for r in o["crossover_makeup_silica"][k]})
    f = o["fixed_langelier_index_pH7.8"]
    print("\nfixed LSI:", {k: (round(v["20C"], 2), round(v["32C"], 2), round(v["per_K_colder_pct"], 2))
                           for k, v in f["cycles"].items()})
    r1 = lambda d: {k: round(v, 1) if isinstance(v, float) else v for k, v in d.items()}
    print("crossing, with margin   :", r1(f["crossing_with_margin_C"]))
    print("crossing, steady limit  :", r1(f["crossing_steady_limit_C"]))
    print("crossing LSI 1.4, silica:", r1(f["crossing_LSI1.4_by_makeup_silica_C"]))
    s = o["silica_law_sensitivity"]
    print("\ndaily margin at 30 C, %:", {k: round(v, 1) for k, v in s["daily_margin_pct"]["30"].items()})
    c = o["calcite_robustness_Riyadh"]
    print("calcite drift against PHREEQC, log units/K:", [round(x, 5) for x in c["offset_drift_35_to_55C_log_units_per_K"]])
    for pH, v in c["by_pH"].items():
        print(f"  pH {pH}: {v['per_K_colder_pct_24_to_32C']:+.2f} %/K, after drift "
              f"{[round(x, 2) for x in v['after_drift_pct']]}, at 28 C {v['binding_at_28C_by_calcite_limit']}")
    loss = [m["loss_pct"] for m in c["skin_5K_hotter"]]
    print(f"skin 5 K hotter lowers the Riyadh ceiling by {min(loss):.1f}-{max(loss):.1f} %")
    print("\ndaily swing:", o["daily_swing"])
    print("fixed 150 mg/L rule:", o["fixed_silica_rule"])
    print("published tower:", o["published_tower"])
    q = o["stored_optimiser"]
    print(f"stored optimiser choices equal to the closed form on the grid: {q['matches']} of {q['of']}")
    print("makeup split, %:", {k: {a: round(b, 2) for a, b in v.items()} for k, v in q["makeup_split"].items()})


if __name__ == "__main__":
    result = run()
    report(result)
    (RESULTS / "reset_direction.json").write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print("\nwrote results/reset_direction.json")
