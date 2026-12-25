# Condenser-water reset and the scaling ceiling

23 December 2026. Script: `scripts/reset_direction.py`. Results:
`results/reset_direction.json`. Test: `tests/test_reset_direction.py`.

**This analysis is post hoc.** It was made after the registered work, on the
unchanged v1.2.1 engine, and it was not pre-registered. It scores no gate and
changes no verdict.

## Result

Amorphous silica is limited at the cold basin, calcite at the hot condenser
tube skin. Colder condenser water therefore moves the two limits in opposite
directions.

| Limit | Water | Cycles at 32 °C basin | Cycles at 20 °C basin | Change per K colder |
|---|---|---|---|---|
| Silica, basin | Dhahran, pH 7.5–8.25 | 4.55 | 3.54 | −2.1 % |
| Calcite, tube skin | Riyadh, pH 7.8 | 8.84 | 10.88 | +1.7 % |
| Fixed LSI 1.4, return water | Dhahran ions, pH 7.8 | 3.38 | 4.44 | +2.3 % |

- The Riyadh water changes its limiting mineral with temperature alone. It is
  silica-bound below 17.8 °C at pH 7.8 and below 29.6 °C at pH 7.5.
- A fixed Langelier index can cross the silica ceiling as the basin cools. On the
  Dhahran ions the crossing is at 14.3 °C for LSI 1.0, 25.1 °C for 1.4 and
  30.7 °C for 1.6. At LSI 0.5 the index stays below the ceiling from 5 to 38 °C,
  and at 2.0 it stays above it. No single temperature is a general threshold.
- When silica binds, the ceiling is `C = S(Tb − ΔT)/c_m`. All 26 stored optimiser
  choices of the margin-sensitivity runs equal this value rounded down to the
  0.1-cycle grid. Both sides use the same solubility law, so this is a
  consistency check and not a validation.
- Inside the calibration range, makeup rose by 3.43 %. Extra evaporation accounts
  for 2.31 points of that and fewer cycles for 1.13.

## How firm it is

- **Silica slope.** A second solubility equation (Gunnarsson and Arnórsson, 2000)
  gives 1.9–2.1 % per kelvin between 15 and 35 °C, against 1.9–2.2 % from the
  engine. The daily margin at 30 °C is 10.5 % with the engine, 10.2 % with the
  second equation and 9.7 % with the enthalpy in phreeqc.dat 3.9.0.
- **Calcite slope.** Calcite missed its registered PHREEQC criterion (89.1 %
  against 90 %, defect 53). Carrying the observed drift of −0.0012 to
  +0.0017 log units per kelvin through the ceiling changes the slope to between
  1.4 and 1.9 % per kelvin. The sign does not change.
- **Which mineral binds is less firm than the slopes.** With SI_calcite ≤ 2.5
  instead of 2.0, the Riyadh water is silica-bound at pH 7.8 and 8.0 at a 28 °C
  basin.

## What it does not show

- The Dhahran silica (26.8 mg/L) is assumed, not measured. The Riyadh water is
  silica-bound on a measured value only at the temperatures given above.
- The direction for silica was already known. US Patent 6,416,672 B1 (2002) lists
  lower solubility in colder water and expects winter scaling.
- The tower in that patent ran at about 198 mg/L silica with almost no deposit,
  1.7 times the solubility used here. The ceiling is conservative for that tower,
  and the tower does not test the slope.
- The skin is held 13.3 K above the basin, which means constant load and flow. The
  engine has no dissolved-CO2 balance. No deposit data support the slopes yet.
- No water saving is claimed.
