"""The post hoc condenser-water reset analysis: artefact against the live engine.

scripts/reset_direction.py takes about a minute, so these tests do not re-run
it. They recompute the few values the conclusions rest on and compare them with
the stored artefact, so the artefact cannot go stale unnoticed (defect 74), and
they check that the artefact still says it was not pre-registered.
"""
from __future__ import annotations

import importlib.util
import json
import math
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("reset_direction", ROOT / "scripts" / "reset_direction.py")
rd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rd)


@pytest.fixture(scope="module")
def art():
    return json.loads((ROOT / "results" / "reset_direction.json").read_text(encoding="utf-8"))


def test_the_artefact_says_it_was_not_registered(art):
    assert "NOT PRE-REGISTERED" in art["status"]
    assert not list((ROOT / "docs" / "staged").glob("*reset_direction*"))


@pytest.mark.parametrize("name,pH,binding", [("Dhahran", 7.8, "SI_silica_am"), ("Riyadh", 7.8, "SI_calcite")])
def test_the_ceilings_recompute(art, name, pH, binding):
    off = art["assumptions"]["skin_minus_basin_K"]
    row = art["ceiling"][f"{name} pH {pH}"]
    for T in (20, 32):
        c, b = rd.ceiling(rd.WATERS[name], T, pH, off)
        i = art["T_basin_C"].index(T)
        assert b == binding == row["binding"][i]
        assert c == pytest.approx(row["cycles"][i], abs=1e-3)


def test_the_two_limits_move_in_opposite_directions(art):
    """The finding. Colder water: fewer cycles on silica, more on calcite."""
    assert art["ceiling"]["Dhahran pH 7.8"]["per_K_colder_pct_20_to_32C"] < -1.5
    for pH in ("7.8", "8.0", "8.25"):
        assert art["ceiling"][f"Riyadh pH {pH}"]["per_K_colder_pct_20_to_32C"] > 1.5
        # and the sign survives the engine's own drift against PHREEQC
        assert min(art["calcite_robustness_Riyadh"]["by_pH"][pH]["after_drift_pct"]) > 1.0


def test_the_silica_ceiling_is_the_closed_form(art):
    row = art["ceiling"]["Dhahran pH 7.8"]
    for T, c in zip(art["T_basin_C"], row["cycles"]):
        assert c == pytest.approx(rd.s_engine(T - rd.SWING_K) / rd.DHAHRAN.SiO2, rel=2e-3)


def test_the_fixed_index_crossing_recomputes_and_depends_on_the_index(art):
    x = art["fixed_langelier_index_pH7.8"]["crossing_with_margin_C"]
    T = x["1.4"]
    lsi = rd.ig.p1_lsi_ceiling(rd.DHAHRAN, T + rd.RETURN_MINUS_BASIN_K, 7.8, 1.4)
    assert lsi == pytest.approx(rd.s_engine(T - rd.SWING_K) / rd.DHAHRAN.SiO2, rel=1e-3)
    assert x["1.0"] < x["1.4"] < x["1.6"]
    # 25 C is not a general threshold: at these two values there is no crossing
    assert isinstance(x["0.5"], str) and "below" in x["0.5"]
    assert isinstance(x["2.0"], str) and "above" in x["2.0"]


def test_the_three_solubility_laws_give_the_stored_margins(art):
    for T in (15, 30):
        for k, f in rd.LAWS.items():
            m = 100 * (f(T) / f(T - rd.SWING_K) - 1)
            assert m == pytest.approx(art["silica_law_sensitivity"]["daily_margin_pct"][str(T)][k], rel=1e-9)
    assert rd.LAWS["engine (3.59 kcal/mol)"](25) == pytest.approx(rd.LAWS["phreeqc.dat 3.9.0 (3.34 kcal/mol)"](25))


def test_the_daily_swing_and_the_stored_optimiser_recompute(art):
    for k, v in rd.daily_swing().items():
        assert v == pytest.approx(art["daily_swing"][k], rel=1e-9)
    q = rd.stored_optimiser()
    assert q["matches"] == q["of"] == art["stored_optimiser"]["matches"] == 26
    for name, s in q["makeup_split"].items():
        assert s["from_evaporation_pct"] + s["from_cycles_pct"] == pytest.approx(s["makeup_change_pct"], abs=1e-9)
        assert s == pytest.approx(art["stored_optimiser"]["makeup_split"][name], rel=1e-9)


def test_the_published_tower_is_reported_against_the_model(art):
    """The one field tower ran above the solubility used here with almost no
    deposit. That must stay visible: the ceiling is conservative for it."""
    assert art["published_tower"]["ratio_to_engine_solubility_at_75F"] > 1.5
    assert math.isclose(art["published_tower"]["circulating_silica_mg_L"], 198.0)
