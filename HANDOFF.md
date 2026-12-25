# Session handoff — Furqan / Mizan

> **CURRENT AS OF 23 DECEMBER 2026.** This is the v1.3.0 state of `main`. The pass
> adds one post hoc analysis and changes no engine code, gate, threshold or stored result.
>
> **State:** `python -m pytest -p no:cacheprovider -o addopts="" -q tests review_tests`
> gives **682 passed, 4 xfailed** · `python src/audit.py` gives **AUDIT PASSED** · register
> unchanged at **78 found / 65 fixed / 13 open**.
>
> **1. Condenser-water reset against the scaling ceiling** (`scripts/reset_direction.py`,
> about a minute; `results/reset_direction.json`; `docs/reset_direction.md`). Not
> pre-registered. On the two effluents studied, a silica ceiling falls by 2.1 % and a calcite
> ceiling rises by 1.7 % per kelvin of colder basin. A fixed Langelier index can therefore cross the silica ceiling, at a
> temperature that depends on the index value and the makeup silica. The file also stores the
> margin under three solubility laws, the calcite slope under the known PHREEQC drift, and the
> split of the makeup change into evaporation and cycles.
>
> **2. `CITATION.cff` repaired.** `cff-version` is the version of the file format and had been
> raised to 1.2.1 together with the software version on 25 November. It is 1.2.0 again.
>
> ---
>
> **AS OF 25 NOVEMBER 2026** — superseded by the block above and kept as the record of that pass. Branch `main`, committed, pushed and
> released as **v1.2.0** and then **v1.2.1** at Furqan's request (JWPE submission).
> This pass re-ran the plant-scale studies the JWPE paper quotes on the site-pressure
> fill law, then again with the daily silica margin enforced (defect 80).
>
> **State:** `python -m pytest -p no:cacheprovider -o addopts="" -q tests review_tests`
> gives **673 passed, 4 xfailed** · `python src/audit.py` gives **AUDIT PASSED** · register
> **78 found / 65 fixed / 13 open** (defect 80 added).
>
> ---
>
> **1. The defect-79 calibration is committed** (b66a814). It was the
> uncommitted state of the 21 October block below.
>
> **2. The plant-scale re-run is done for the artefacts the paper quotes.** It was
> pre-registered (21 October plan plus the 24 November addendum, committed in
> b42039c before any new-law output existed). The 21 October attempt had stopped
> part-way. Its partial outputs were moved out of the repository, and none is used.
> A sea-level copy reproduced every stored artefact first, so the changes are the
> fill law's alone. **No verdict moved.** V5 water 4.38 → **4.52 %** (FAIL), cost
> 3.91 → **4.19 %** (PASS), V7 15.01 → **15.14 %** (PASS, interval now +0.8 to
> +22.5 %). Annual TMYx, inside the envelope: energy 8.82 → **8.64 %** saved, water
> −3.22 → **−2.52 %**. Outside it, **energy changes sign**: +0.95 → **−0.80 %**.
> Ceilings move by under 0.1 cycle: Dhahran median 4.50 (silica, basin), Riyadh
> 8.93 (calcite, skin). W1 (station humidity) was rebuilt from the committed
> climatology because the raw ISD-Lite files are not here. It reproduced the stored
> sea-level W1 to 0.004 points against a 0.01 bar, and on the new law the
> whole-year water saving is −0.34 % (was −2.64 %), still negative. Full supersession table in the register.
>
> **3. Still on the sea-level law** (left out by the addendum before the run):
> `annual_datacentre.json`, the diurnal, CDU-hybrid, joint-policy, corrosion-floor
> and ceiling-condition studies, `chiller_feasibility.json`, `fouling_energy.json`,
> `pitch_artifacts.json`. Do not quote a site-pressure figure for any of them.
> Defect 42's Frankfurt bypass finding stays unverified.
>
> **4. Pins updated, tolerances not.** Five test pins moved with the artefacts
> (V5 water and cost, the V7 margin, and the gate-uncertainty spreads and bar), each
> with a dated comment. The gate-uncertainty campaign constants come from
> `results/campaign_error_model.json`. `CITATION.cff` is corrected (brucite and
> calcium phosphates at the skin, not magnesium silicate; sole author) and set to
> v1.2.0.
>
> **5. Defect 80 (OPEN): the registered plant-scale optimiser omits the daily silica
> margin.** An external review found V5/V7 and the annual study hold the optimiser to
> the steady-state silica limit on a 1-cycle grid, so it chose 5.0 cycles above the
> paper's 4.48–4.72 ceiling. A sensitivity registered before it ran (137d0e7) re-ran
> them with the margin at each candidate's basin temperature on a 0.1-cycle grid.
> Results: V5 water **3.95 %**, V7 **14.64 %** (below 15 %; equal by coincidence to a
> superseded early figure), annual TMYx inside the
> envelope energy **9.10 %** saved and water **+3.43 %**, whole year water **+1.08 %**
> (TMYx) and **−1.56 %** (W1). In cool hours the fan-cooled basin lowers the silica
> ceiling, so cycles fall to 3.4–3.9. The registered verdicts are unchanged; the paper
> now leads with the margin-enforced figures. `controller.optimise` has an opt-in
> `saturation_limits_fn`, and `gate_v5` and `run_annual` have opt-in `optimise_kwargs`.
> Supersession table in the register.
>
> ---

> **AS OF 21 OCTOBER 2026** — superseded by the block above and kept as the record of that pass. This pass closed defect 79
> (committed on 24 November 2026 as b66a814).
>
> **State:** `python -m pytest -p no:cacheprovider -o addopts="" -q tests review_tests`
> gives **673 passed, 4 xfailed** · `python src/audit.py` gives **AUDIT PASSED**, 71 assertions ·
> register **77 found / 65 fixed / 12 open**. This laptop had no `netCDF4`, although
> `requirements.txt` lists it. Without it `tests/test_dataset_dedup.py` skips and one
> regression test fails on import, so install it before trusting a count.
>
> ---
>
> **1. Defect 79 is fixed: the Almería tower is now calibrated at its own pressure.**
> The pilot tower stands at 497 m (Solargis site report SG-01-2016), and every row
> had been solved at 101,325 Pa. The plan was written first
> (`docs/staged/almeria_site_pressure_preregistration.md`, SHA-256 stored in
> `results/calibration.json`): standard-atmosphere **95,495 Pa** for all 147 rows,
> re-fit on the 115 Exp2 rows, one score on the 32-row holdout, thresholds
> unchanged. Before the run, the new code reproduced the sea-level result to 6e-11.
> **The fill law moves, c 1.2401 → 1.1729 and n −0.5014 → −0.5951. No verdict
> moves:** V1 outlet MAE **0.600 → 0.542 K, PASS**; V1 heat rejection **6.27 % →
> 6.09 %, FAIL**, 0.09 points over; V2 evaporation **10.80 % → 10.02 %, FAIL**.
> MAE/u_c 2.82 → 2.56. The campaign-to-campaign spread in c falls 21 % → 16 %, so
> about a quarter of what read as fill drift was the pressure error. Both
> per-campaign re-fits still sit inside 8 % (6.40 %, 7.42 %), so the V2 diagnosis
> stands. 0.542 K equals the superseded 50-row figure of defect 51 to three
> decimals. That is a coincidence, not a reversion.
>
> **2. What still carries the sea-level fill law.** V5 and every plant-scale study
> (`controller_summary.json`, the annual, data-centre, diurnal and CDU runs,
> incumbent gap, corrosion floor) were not re-run, and neither was
> `results/v2_diagnosis.json`, which has no generator. Re-running them belongs with
> defect 77's re-fit, which needs the same cascade. The register lists each one
> under "What the defect-79 rescore did NOT re-derive". The 21.9 °C annual bin edge
> is unchanged and now sits inside the site-pressure training range (22.3 °C).
> **One plant-scale finding is now unverified:** defect 42's cold-air miss, that fan
> turndown alone cannot hold the silica floor and Frankfurt needs a tower bypass.
> On the new law the 16 °C test point reaches the floor at 25.6 % fan, and so do
> 12, 10 and 8 °C. At sea level the low-fan solves fail, so part of the miss may have
> been the solver. The two defect-42 tests are pinned to the sea-level law so they
> still test the reporting path. Do not repeat the bypass claim until the
> four-region run is repeated.
>
> **3. Two generators found stale on the way.** `src/make_report.py` carried typed
> literals ("a 21 % spread", "roughly 14 %") and now reads them from the artefacts.
> `src/make_deck.py` would revert the 24 September OLI and brucite corrections if
> re-run, so `docs/deck_content.md` was edited by hand. **Do not regenerate the deck
> until the generator is brought up to the document.**
>
> **4. The JWPE paper** (`E:\Startup\paper-jwpe`) is updated to these numbers and
> rebuilt. See its README.
>
> ---

> **AS OF 24 SEPTEMBER 2026** — superseded by the block above and kept as the record of that pass. Branch `water-modes-and-cdu`. This pass
> took an independent review workspace's newest engineering work into the
> repository and registered what came with it. The repository is **public**
> (github.com/furqan5/mizan), under PolyForm Noncommercial.
>
> **State:** `python -m pytest -p no:cacheprovider -o addopts="" -q tests review_tests`
> gives **665 passed, 4 xfailed** · `python src/audit.py` gives **AUDIT PASSED**,
> 71 assertions · register **76 found / 64 fixed / 12 open**. Note `pytest.ini`
> selects only `tests/`, so `review_tests` has to be named explicitly or 282 of
> those tests never run.
>
> ---
>
> **1. The 20 September review patch is applied, at commit 7878c79.** R1–R8:
> the equal-TDS thermal cache collision, nonfinite/missed-scan interlock inputs,
> the missing-optimiser-result bypass, the empty permit table, the infeasible
> chemistry search anchor presenting a lower bound as feasible, an explicit
> heat-flux/film/deposit resistance network in `src/surface_temperatures.py`,
> registered-run provenance in `src/evidence_run.py`, and the stale incumbent
> prose. Its author is preserved on that commit. **Do not re-apply it.**
>
> **2. Four dynamic components are ported, additive and opt-in.**
> `src/inventory_ledger.py` (conserved imposed-flux ledger over 18 analytical
> components, UNKNOWN stays unknown, a negative remainder rejects rather than
> clipping), `src/thermal_dynamics.py` (constant-cp energy nodes, an epsilon HX
> pass, a chiller pass, and a tower pass that prescribes HOT flow and reconciles
> the core's cold-flow argument), `src/solution_mass_bridge.py` and
> `src/control_timeline.py`, with `scripts/dynamic_component_evidence.py` and
> four `docs/*_scope.md` registrations. **Test counts, from this session's
> collection: 62 inventory + 58 thermal + 67 mass bridge + 95 timing = 282**,
> which is what the source claimed. Two existing modules gained opt-in paths
> only — `chiller_power_biquad(strict_domain=True)` and
> `solve_outlet_temperature(conservative_energy=True)` — and existing
> behaviour was **proven** unchanged rather than assumed: `tests` plus the six
> earlier `review_tests` files give 383 passed, 4 xfailed and AUDIT PASSED both
> with and without those two edits.
>
> **3. Defect 77 (OPEN): the Poppe solver stops closing energy once the exit air
> fogs, and half the calibration dataset is in that region.** At the registered
> condition the historical temperature-coordinate solver misses air/liquid energy
> closure by **1.8373 kW** against 0.0356 kW allowed on a 3562.3 kW duty. It is a
> regime boundary, not a step-size error: RH 0.20–0.60 closes to 2.15e-05 kW,
> RH 0.70–0.95 fails at 1.84–3.04 kW, and 160 against 320 RK4 steps moves
> the outlet by 1.29e-09 K. **70 of the 147 field-validated calibration rows are
> in the failing region**; at the published fill law the forward-prediction MAE
> moves 0.4856 → 0.5061 K and the worst row's outlet by 2.5382 K. The
> corrected integrator is ported and closes the same case to −2.93e-06 kW, but
> it stays opt-in, so no published number has moved. Closing the row means
> re-fitting the fill law and regenerating everything beneath it.
>
> **4. Defect 78 (OPEN): the hot skin is evaluated at the bulk pH, which
> implicitly adds alkalinity — and the direction is the reassuring one.**
> Every production caller passes one pH to both evaluation points, and the engine
> carries no CO₂(aq) species and no proton balance, so pH cannot respond to
> heating at all. Against a conserved DIC-and-alkalinity pass built from the
> engine's own carbonate constants, holding pH implies adding
> **8.9192e-06 to 3.7861e-05 eq/kgw** at the published 45/32 °C, pH 8.25
> point. That **overstates** SI_calcite at the skin by **0.0539–0.0849**, so
> the current convention understates the ceiling and can never inflate it. **The
> headline field-validated ceiling does not move at all — 5.0233 cycles both
> ways —** because amorphous silica binds there and silica is evaluated at the
> cold basin. The Riyadh refinery water's calcite-bound ceiling does move,
> **4.5171 → 4.9148 cycles**. The thesis is unchanged; nothing in the engine
> was touched.
>
> **5. Defect 53 is refined and still open, and the CaHCO3 provenance is now
> settled.** Changing the calcite phase constant alone would leave **17 of 128**
> calcite points failing instead of 14. The dominant term is the CaHCO3
> association constant: on a common `Ca + HCO3` basis ours is **+1.1060 at
> 25 °C**, which reproduces **phreeqc.dat v3.7.3** to 2e-04 log units, while
> the pinned v3.9.0 reference ships **−4.0571**. v3.8.6 and v3.8.8 both carry
> the older value, so this is an **upstream database revision between v3.8.8 and
> v3.9.0, not a transcription error here**. Do not insert the newer constant to
> make the grid agree.
>
> **6. Say nothing about speciation being unique to us. OLI Systems already
> sells it.** Verified against OLI's own public pages, 24 September 2026: `OLI
> Flowsheet: ESP` plus the `OLI Process API` is a published cooling-tower digital
> twin that *"calculates scaling tendencies based on full ionic speciation"*,
> runs against plant historian data in a cloud loop, and recommends an optimised
> blowdown rate. Three claims are **withdrawn outright**: that speciation for
> cooling water exists only offline, that nobody builds a real-time chemistry
> twin of a tower loop, and that the chemistry pitch competes with nobody. What
> their published material does not carry is an **energy objective**, an
> **air-side handle**, evaluation at the **hot surface**, a **discharge ceiling**
> beside the chemistry one, or closed-loop operation — and that is absence of
> documentation, not a limit on their simulator. The surviving claim is the
> **coupling**, not the chemistry. `docs/prior_art_esc.md` holds the
> element-by-element breakdown; `HANDOFF.md`, `docs/handoff_external.md`,
> `docs/market_dossier.md`, `docs/prior_art_datacenter.md`,
> `docs/incumbent_gap.md` and both deck documents are corrected to that width.
> Also corrected: the measured-Riyadh comparison against **LSI 2.5 is an assumed
> treatment limit, not observed incumbent practice** — the operators actually
> in the repository report LSI 0–0.5 and 1.4, which is *below* M.
>
> ---

> **AS OF 18 SEPTEMBER 2026** — superseded by the block above and kept as the record of that pass. Branch `integrate/sep17`. Six branches
> worked in parallel on 17 September and are merged here; each staged its defects
> and its stale-number list instead of editing shared documents, and this pass
> applied all of it. The repository is **public** (github.com/furqan5/mizan),
> under PolyForm Noncommercial.
>
> **State:** 296 tests pass, 4 registered xfails · audit passes · register
> **74 found / 64 fixed / 10 open**.
>
> **Read this block before you say anything to anyone.** Four of the seven items
> below change a sentence that is currently in the deck.
>
> ---
>
> **1. The one measured Gulf TSE assay is NOT silica-bound, and the silica thesis
> now rests on an assumption that measurement contradicts.**
>
> NACE CORROSION/96 Paper 577, Table 1, prints **silica 8 mg/L**. The repository
> carried **18 mg/L, labelled MEASURED**, because the value was taken from the
> PDF's text layer, where the table's vertical rule had been read by OCR as a
> leading "1" (defect 67). The page itself was read at high resolution and every
> other row of the table checked against it.
>
> On the corrected water **calcite binds at every scored condition and at every
> acid pH**. The incumbent-gap ceiling on that water moves **6.72 (silica) → 8.91
> (calcite)** at pH 7.8, and the Cycle Ceiling Report stays at **4.52 cycles,
> calcite-bound** (4.5168 → 4.5171). The only silica-bound TSE left in the package
> is `ARAMCO_FIELD_VALIDATED`, whose **26.8 mg/L is ASSUMED** — imported from
> Salbukh brackish groundwater, not an assay of that water. The data-centre silica
> floor rests on the same assumed number: at 8 mg/L **there is no floor at all at
> 3–7 cycles**.
>
> Say it plainly: *the silica story is a hypothesis about Gulf treated effluent,
> and the single measurement we hold points the other way.* **One site assay
> decides it**, and that is now the highest-value thing anyone can do for this
> product.
>
> **2. Two calibration gates now fail, after the Almería data was de-duplicated.**
>
> The published dataset loads as 165 rows but holds **147 distinct measurements**:
> the Exp3 file repeats Exp1 rows 0–16 exactly, and one of those is also a
> training row (defect 51). The 50-row holdout was 32 distinct rows. Re-scored, as
> pre-registered before the run and with no threshold moved: **heat rejection
> 5.94 % PASS → 6.27 % FAIL**, **evaporation 9.90 % → 10.80 %, FAIL either way**.
> Outlet MAE 0.542 → 0.600 K, still a pass. **Three of six gates now fail**, and
> the reason the count went up is that a contaminated split had been flattering
> one of them by 0.06 points.
>
> **3. The chemistry engine fails its own registered PHREEQC benchmark.**
>
> "Benchmarked against PHREEQC 3.9.0" had rested on a single composition. The
> pre-registered grid — 4 waters × cycles 1–8 × 25/35/45/55 °C — gives **95.7 % of
> 416 indices within tolerance overall, but calcite 89.1 % against a 90 % bar:
> FAIL** (defect 53). Every one of the 18 failures sits at **45–55 °C and low
> ionic strength**, and calcite is the mineral that binds on the measured Gulf
> assay. Quote the measured share, never the word "benchmarked" on its own.
>
> **4. Weather: the annual water saving does not survive a change of source.**
>
> **+1.31 % on the TMYx file's humidity and −2.64 % on Dhahran station humidity.**
> Hours above the calibration edge are **40.5 % of the year on TMYx and 24.3 % on
> station humidity**. The energy-led framing survives both sources; **a positive
> annual water saving does not.** Never state one without saying which weather
> file it came from.
>
> **5. The discharge permit is harder than the package has been saying.**
>
> RCER-2015 Table 3C prints nitrate as **10 mg/L daily maximum and 1 mg/L monthly
> average**. The package's 3.33-cycle headline was the daily maximum. On the
> monthly average this makeup is already at 3 mg/L, so **no cycle count complies
> at all** (defect 69). Reported, not imposed — RCER covers Jubail and Yanbu and
> the assay is from Riyadh — but the sentence "the permit binds before the
> chemistry does" is now much stronger than it was.
>
> **6. Safety: the interlocks exist in software; the hardware does not.**
>
> The overnight makeup-trip incident that destroyed a real plant's tubes is now
> simulated against a pre-registered fault matrix. **Without interlocks the basin
> pH crosses 6.5 at 51.5 minutes** after the trip and falls to 1.82; **with them
> the acid stops on the same scan as the fault** and pH never leaves 8.0. What is
> still missing is physical: an **independent low-pH trip** wired outside the
> controller, and a **watchdog** that closes the dosing valve when the controller
> stops. Neither has been bought. Two matrix rows also fail as registered (F3 at
> 149 s against 61 s, F4a at 768 s against 601 s), and the registered fail-safe
> itself empties the basin sooner during a makeup loss (defect 56). **Do not
> connect this to a dosing pump.**
>
> **7. The data-centre numbers on slide 6 were a pump-law artefact.**
>
> The Dhahran **PUE of 3.537** came from an uncapped cubic secondary-pump law held
> to a 42 °C cold-plate return that no Dhahran design hour can reach: two hours
> drew **233–265 MW of pumping for a 9 MW hall** (defect 63). At the GPU OEM's
> published return point all four regions sit at **1.035–1.049**. And
> **"+$9.8M/yr to bound Frankfurt" came from holding cycles fixed at 5**; when the
> controller is allowed to choose cycles it is **−$93k/yr** — a saving, not a cost
> — with Loudoun at +$30k and Balloki at −$21k, for 3.7–4.7 % more makeup (defect
> 64). **Withdraw the dollar cost of bounding. Do not replace it with a new dollar
> figure** until `generate_pitch_artifacts.py` is recomputed.
>
> ---
>
> **What still stands, unchanged by any of the above:** the water saving is
> negative inside the validated envelope and positive only outside it, so lead
> with energy and treat water as the thesis a pilot exists to test (defect 48,
> figures moved by defect 60: inside 5,209 h, water **−3.22 %**, energy
> **+8.82 %**; extrapolated 3,551 h, water **+5.41 %**, energy **+0.95 %**).
> Measuring the chemistry still costs more than the chemistry saves — $120–185k
> per tower against an $89k/yr saving — so the skid buys cheap instruments
> (~$23–30k installed) and *computes* the rest (defect 47). Skin ΔT is derived,
> not assumed (7.45 K, 0.055 cycles/K, not load-bearing). Mg-silicate is a brucite
> criterion and is enforced; its constant was wrong in temperature and is fixed
> (defect 57).
>
> **And one claim that needs three qualifications now:** the 316 stainless figure.
> **1.85 cycles is a guidance screen, not a measured onset**; it is **this water**
> (0.76 cycles on the Dhahran TSE at 528 mg/L chloride); and it reaches a CDU
> plate only where the facility loop is **open** to the tower, because the CDU's
> technology-cooling side is a closed loop that never carries tower water (defect
> 65). The finding survives as "check the alloy, the chloride and the topology";
> it does not survive as "CDU plate packs are routinely 316, so this binds".
>
> **Tagline:** *"The limit, computed."* — in `src/brand.py`. Chosen partly
> because it survives all of the above, where a tagline about saving water would
> not.


> **SUPERSEDED IN PART — 10 September 2026.** Four chemistry defects were found
> and fixed (register 24-32) and defect 17 was resolved. Every annual figure in
> this document moved, and the *narrative* moved with them: water was the
> headline term and is now the smallest one.
>
> | | as written here | corrected |
> |---|---|---|
> | annual makeup water | 8.8 % | **2.72 %** |
> | annual operating cost | 6.4 % | **3.77 %** |
> | annual electrical power | 5.4 % | **4.33 %** |
> | V5 water gate | 10.83 %, failed | **6.65 %, still failed** |
> | ceilings | 6 and 7, gypsum | **5 and 6, amorphous silica** |
>
> Inline figures below are tagged where they occur. **The pitch is not rewritten
> here — that is a founder decision**, because energy is now the largest term and
> `docs/prior_art_esc.md` shows the energy half is prior art seven times over.



**Paste this whole file as the first message of the next session.**

---

## Who and what

Furqan Shakeel, an energy engineer in Lahore, building Mizan as a solo founder.

**FURQAN** — the parent. *"The criterion for energy."*
Deep physics and physics-informed AI for hard energy infrastructure — we separate what is measured from what is merely modelled. Furqan (الفرقان), from the Arabic root **f-r-q**, to separate: the criterion that distinguishes the true from the false. The name is the method, not decoration.

**MIZAN** — the first venture. *"The balance between energy and water."*
A retrofit supervisory controller for cooling-tower / condenser-water loops in Gulf district cooling. Mizan (الميزان): the balance, the scale, the measure held level.

Brand strings live in one place: `src/brand.py`. The report title page, the deck title slide and the running footers all read from it.

- **Engr. Furqan Shakeel** — Founder. Physics core, product and customer development. engr.furqan.shakeel@gmail.com · linkedin.com/in/furqan-shakeel

*Team, 19 Sep 2026:* Mizan is a solo-founder company. Damia Baig and Muhammad Ahsan were named as co-founders in earlier versions of this repository and in the DTV submission of 31 Aug 2026; their contact details have been removed from this public file. `LICENSE` and `CITATION.cff` name Furqan Shakeel alone, which matches the commit history: every commit is his.

Target: **DTV .dvp Cohort 2** (Dhahran Techno Valley / KFUPM), then QDB Pre-Accelerator, then YC. **DTV excludes SaaS** — the product is a physical retrofit device, sold as capex plus an annual recalibration licence.

Working directory: `C:\Users\Nouman\Desktop\Furqan's Docs\Startup\mizan`

---

## The product, in one paragraph

A sensor skid (conductivity, pH, ORP, temperature, makeup and blowdown flow) plus a motorised blowdown valve and edge compute, speaking BACnet/Modbus. It co-optimises **fan speed, blowdown and acid dose** against **ion-specific mineral saturation evaluated per mineral at the temperature where that mineral is least soluble** — calcite and magnesium silicate at the hot condenser skin; amorphous silica at the cold tower basin. **Gypsum is also routed to the skin, and defect 23 records that on this water that is the permissive choice, not the conservative one:** SI_gypsum has an interior minimum at 43.4 °C, so the skin is the *least* saturated point and the basin is worse by 0.0068 log units at 6 cycles. The integer ceilings do not move (max cycles 6.672 at the skin against 6.606 at the basin), but the one-line claim must not say gypsum saturates at the wall. Ships read-only in shadow mode.

---

## The differentiation claim, as narrowed by evidence three times

**Not ours** (all confirmed taken): ion-association/Pitzer speciation (French Creek since 1990, OLI Systems); skin-temperature saturation (ChemTreat US 11,780,742 B2, granted Oct 2023 — US + PCT only, **no Gulf family member**); blowdown control on a saturation index (US 4,460,008 / 4,464,315, 1984, expired); **and, verified 24 September 2026, real-time full-speciation cooling-water optimisation — OLI Systems publishes a cooling-tower digital twin on `OLI Flowsheet: ESP` and the `OLI Process API` that calculates scaling tendencies from full ionic speciation against live historian data and recommends an optimised blowdown rate.** That last one removes a class of claim rather than a single sentence; `docs/prior_art_esc.md` records what their published material does and does not cover.

**What is open.** Three independent literature sweeps found nobody doing this, and the OLI check did not touch it:

> *"No academic paper, patent, or commercial product literature describes a closed-loop control scheme where a chemical saturation limit directly bounds or dynamically alters the mechanical thermal energy optimizer."*

The OLI material is the nearest thing found to the contrary and it does not reach it: the published decision variable is **blowdown rate**, the published cooling-tower economics carries **makeup water and blowdown disposal cost but no electricity**, there is **no air-side handle**, and the mode is **advisory**. Read that as absence of documentation, not as a limit on what their simulator could be made to do.

---

## Validated results — all reproducible, all in `results/`

```
V1  outlet water temp MAE      0.542 K   <= 1.00 K    PASS
V1  heat rejection MAPE        5.94 %    <= 6.00 %    PASS   [superseded: 6.27 % FAIL on the de-duplicated holdout, defect 51]
V2  evaporation vs measured    9.90 %    <= 8.00 %    FAIL, and now DIAGNOSED
V3  bulk overstates limit      6.9-7.1 % typical, 15.2-15.6 % fouled
V5  total cost reduction       5.75 %    >= 3 %       PASS
V5  makeup water reduction     10.83 % [SUPERSEDED 10 Sep 2026 -> 6.65 %]   <  15 %      FAIL, reported as a failure
V5  skin SI violations         0                      PASS
V5b physical wall              7 cycles, gypsum -- and the cost curve NEVER TURNS OVER
                               before it. Cost falls monotonically to 6, the last
                               feasible point. There is no interior economic optimum
                               on this water; the economics point straight at the wall.
ENERGY (reported, NOT a gate)  2.86 % mean total electrical power reduction across
                               all 5 V5 conditions; 12.35 % in the winter one, and
                               -1.79 % at Dhahran summer peak, where the optimiser
                               correctly SPENDS power to save water.
                               5.36 % across a Dhahran year, as a ratio of totals --
                               and essentially ALL of it comes from the cool half of
                               the year: 10.37 % across the cool half against 2.06 %
                               across the hot half.
V6  Mg-silicate envelope       safe <34 C skin; depositing >46 C at Gulf pH 8.5-9.0
```

Thresholds were fixed and printed **before** fitting. The water gate fails and stays failed — do not rescore it.

### The energy term is now reported separately (added 30 Aug 2026)

Electrical power was always the FIRST TERM of the controller's objective —
`cost = elec x P_total + water + acid + antiscalant`, with `P_total = P_fan + P_chiller`
([controller.py:186](src/controller.py) and again in `_cost_at_ph`). It is the only reason
fan speed is an actuator at all. But it was monetised into `cost_pct` and never reported
on its own, which made an energy venture look like a water venture. `run_controller.py`
and `annual.py` now emit it. **It is a reported diagnostic, not a pre-registered gate** —
attaching a threshold after seeing the answer is not a test.

**SUPERSEDED 17 September 2026 (defect 60).** The bins below were eight equal-hour
bins whose membership was decided by centroid; they are now cut at the 21.9 °C
validation edge and shared 5/3 by hours, and the correlation across them is
**r = -0.714** (it was -0.836 on the pre-fix artefact, so documents quoting
r = -0.66 were already stale before that). The half-year table below has not been
regenerated and is kept as the record of what the study said.

**The finding that came out of it.** Across eight equal-hour wet-bulb bins of a Dhahran
year the energy saving and the water saving are **anti-correlated, r = -0.548**:

```
cool half (4,380 h, wb  9.7-19.3 C)   energy 10.37 %   water  7.18 %   cost 9.10 %
hot  half (4,380 h, wb 21.4-28.5 C)   energy  2.06 %   water  9.79 %   cost 4.74 %
hours-weighted year                   energy  5.36 %   water  8.81 %   cost 6.44 %
```

*(Ratios of hour-weighted totals, recomputed 4 Sep after defects 15 and 16. The
anti-correlation is now r = -0.548 across the eight bins.)*

Total cost saving stays between **3.6 % and 10.4 % in every bin**, produced by a
different physical mechanism in each half. A water controller collects almost nothing
across the cool half; an energy optimiser collects almost nothing across the hot half.
**This is the strongest argument in the package for coupling the two models**, and it was
invisible until the energy term was pulled out of the cost figure.
Figure: `figs/seasonal_handoff.png`, generated by `fig_seasonal_handoff` in `make_figures.py`.

> **AMENDED 7 September 2026 — do not quote the correlation coefficient.**
> `src/annual_datacentre.py` re-runs this sweep changing exactly one thing: the
> comfort-driven load model `clip(0.55 + 0.45 (T_db - 18)/28, 0.35, 1)`, which
> is tagged `[A]` in `annual.py`, becomes a flat data-centre load of 0.90.
> **At flat load r = +0.439. The correlation changes sign.**
>
> In district cooling, cold hours are also *light* hours, so a large part of
> r = -0.548 is a **load artefact**, not a fact about the weather. The coupling
> claim above was resting on an assumption rather than on a measurement.
>
> **The coupling argument survives, and the surviving form is stronger because
> it does not depend on the load model at all.** Argue it from the seasonal
> profiles: across the hot half a pure energy optimiser collects **1.39 %**;
> bin 6 goes **negative at -0.56 %**, because the optimiser correctly *spends*
> power to save water, which no energy-only controller would ever do; and
> across the cool half the split is even, 11.91 % energy against 10.75 % water,
> so a water-only controller leaves half of it behind.
>
> Data-centre load is also better commercially on every axis: energy 6.48 %
> against 5.36 %, water 10.67 % against 8.81 %, cost 7.80 % against 6.44 %, and
> **$117,760/yr against $76,236** at the same 10 MW nameplate. But **more of
> that money rests on extrapolation**: the water saving is now flat across both
> halves (10.75 vs 10.60), so roughly half of it sits above the validated
> 21.9 °C wet-bulb, where under district cooling the value sat in the validated
> half. Artefact: `results/annual_datacentre.json`. Five predictions were
> pre-registered before the run; P1 and P4 failed and are reported as failures.
> Analysis in `docs/datacentre_strategy.md` Part 4.

### A factual error was found and corrected in the generators

`make_report.py` and `make_deck.py` both asserted unconditionally that the economic
ceiling is where "total cost turns back up". On this water it does not — the V5b table
printed directly beneath that sentence shows cost falling monotonically from $209.08/h
at 3 cycles to $191.22/h at 7. `run_controller.py` already branched on a `turns_over`
flag and printed the correct text; the two document generators did not. Both now branch
the same way. The old LaTeX PDFs in `build_tex/` and the shipped zip still carry the
wrong sentence.

The corrected framing is also the stronger one: where a cost curve turns over, an operator
following the money stops short of the wall by themselves. Here the money points straight
at it, and LSI-based control cannot see gypsum at all.

**Gate V2 now FAILS, and the earlier pass was not real.** The drift constant was `0.0005` used as a FRACTION of circulating flow -- the modern eliminator rating of 0.0005 **per cent** with its percent sign dropped, and so a hundred times too much drift. `tower.drift_loss` feeds `calibrate.py`, so that inflated term was padding predicted water consumption by about five per cent, which is most of the distance between the 7.11 % previously reported and the 8 % threshold. With a defensible 0.001 % the holdout scores **9.90 %**.

The shortfall is campaign-dependent: Exp2 (the training campaign) 0.83 %, Exp1 9.88 %, Exp3 8.60 %. Regressing the residual on circulating flow (a fixed bleed) gives R2 = -0.06; on evaporation (a model deficiency) gives R2 = 0.06. Neither explains it. What does fit is that the model matches the campaign it was identified on and not the two it was not -- the same campaign-to-campaign movement already documented in the fill characteristic. Two candidates stay open `[VERIFY]`: the measured channel is TOTAL water consumption, so it includes any bleed, and the rig's bleed policy and drift-eliminator rating are both unpublished.

**The cause is now established and the [VERIFY] is closed.** Two explanations
were possible and they make OPPOSITE predictions, which is what made the
question answerable: an unaccounted bleed in the measured channel, or the
fill characteristic drifting between campaigns. Re-identifying the fill law
per campaign cannot help if it is a bleed -- a bleed is a term the model does
not contain -- but should close the gap if it is drift.

```
campaign   identified c   evaporation MAPE with its own fill law
Exp1          1.5320                6.55 %
Exp2          1.2401                7.80 %
Exp3          1.3826                4.50 %
```

**Every campaign falls inside the 8 % gate** (worst 7.80 %). The bleed
hypothesis is REJECTED. The fill coefficient moves **23.5 %** across four
years -- the same drift already measured in the thermal channel, now confirmed
independently in the water channel.

So V2 fails as a SINGLE-CALIBRATION gate, for a physical reason and not a
modelling one: the gate holds one fill law fixed while the tower itself
changed. The model is not deficient; the assumption that a tower's
characteristic is constant is. That points the same way as the commercial
argument -- **periodic recalibration is a functional requirement, and this
gate measures how fast a fixed characteristic goes stale.**

**Do not restore the old drift value to recover the pass.** See
`docs/defect_register.md`, which separates defects (seventy-eight found,
sixty-five fixed, thirteen open) from gate outcomes (three passed, three failed, all
diagnosed).

**The water gate is now DIAGNOSED, and that is worth more than passing it.** Makeup = evaporation x C/(C-1), so the saving available from cycles alone is arithmetic: 7 cycles gives 12.50 %, 8 gives 14.29 %, and **15 % requires 8.5 cycles**. Gypsum saturates at **7** -- defect 15 moved the wall in by one cycle, so the criterion is further out of reach than when it was written, not closer. The criterion was written on the far side of a wall that had not been found yet, and gypsum saturation is not pH-sensitive, so the acid lever that buys cycles against calcite cannot move it. No control strategy of any kind reaches 15 % on this makeup water. The controller gets to 10.83 % [SUPERSEDED 10 Sep 2026 -> 6.65 %], and it lands on **6 cycles** in every condition -- so cycles alone (10.00 %) accounts for almost all of it, with the air-side lever adding the remainder and moving individual conditions from 7.27 % to 12.71 %.

**Two different walls were being reported as one. RESOLVED 4 September.** V5 stops at 6 cycles, which its own log calls "the chemistry constraint boundary". V5b used to report the gypsum wall at 8 -- but it ran at *Dhahran summer humid*, one of the two conditions V5 then discarded as infeasible, and its output said `10 of 10 cycle counts sit outside the machine's validity envelope`. Registered as defect 14 and **closed the same day by defects 15 and 16 rather than by a reporting judgement**: with gypsum on a solubility that can turn over, and the chiller selected at design rather than at ARI, the ceilings come out **6 and 7 at all five conditions**, every row inside the envelope. The condition-dependence was an artefact, not a fact about the water.

The two-ceilings *result* was never in doubt and is unchanged: two distinct limits, binding mineral gypsum, invisible to LSI. What moved is the pair of integers, and **6 and 7 are now the most stable numbers in the package** -- they no longer move with the weather, and defect 19 showed they no longer move with the assumed skin temperature either. **The pre-registration was mis-specified, not merely missed** -- check a threshold against the system's physical ceiling before fixing it.

---

## Key findings, so they are not re-derived

1. **Fan correlation units.** The PSA dataset's `w_fan` column is a percentage but the published air-flow correlation takes **hertz**. Read as percent it turns over at 62 % (air flow falling as the fan speeds up). Cost ~1 K of accuracy and a +1.5 K bias before it was caught.
2. **Silica is prograde** — it binds at the *cold basin*, not the hot skin. Industry uses a static "150 mg/L" rule regardless of basin temperature; the true ceiling moves **95 → 143 mg/L** across 15–35 °C, i.e. the standard rule is **non-conservative by 37 % at a winter basin**.
3. ~~**At realistic Saudi silica (26.8 mg/L, Salbukh measured) the model computes 4.4–4.9 max cycles — the industry's empirical band is 3.5–5.0.** A first-principles limit landing on observed practice is the strongest validation in the package.~~ **WITHDRAWN 18 September 2026.** Two things went wrong with this sentence. The corrected engine computes **5.84** cycles on that water, which is *above* the 3.5–5.0 band rather than on it — and being more permissive than the operators is the direction that scales a condenser. And 26.8 mg/L is **assumed**, imported from brackish groundwater; the only measured Gulf TSE silica this package holds is 8 mg/L (defect 67), on a water that is calcite-bound.
4. **Magnesium silicate binds before amorphous silica** on Gulf water. Sepiolite was the wrong proxy (kinetically inhibited, gave indices forbidding all operation). Industry uses an **empirical Mg × SiO₂ product**: 35,000 standard / 25,000 utility, with **Mg as ppm Mg²⁺** — the "as CaCO₃" reading gives 2.78 cycles, below observed practice, so it is wrong.
5. **V6, the sharpest result.** Two-step mechanism: brucite precipitates at the skin, then reacts with silica. Brucite's saturation pH is retrograde, so **deposition occurs when bulk pH > pH_s(brucite) at the skin**. The same tower deposits at high load and not at low load. Needs thermal model + chemistry model + acid actuator together.
6. **Chiller model, now a named machine.** Carnot (η=0.55) overstated the value of cooling the condenser by ~60 %. Replaced with the EnergyPlus `Chiller:Electric:EIR` bi-quadratic, coefficients from **York YT 1758 kW (500 TR) / 6.28 COP / inlet vanes**, `datasets/Chillers.idf` lines 6001-6083 (CoolTools library). Chosen because its reference point IS the AHRI 550/590 rating point and its curves are fitted over **15.56-35.00 °C entering condenser water** — the Gulf range; most of the library stops at 26.11 °C. Gives 2.36 %/K over 30-36 °C against 2.62 % for the untraced set it replaced.
   - **The Gemini chiller report returned NULL on this.** The coefficients ship inside EnergyPlus. Parse `datasets/Chillers.idf` directly — 160 machines, 110 water-cooled centrifugal.
   - **ASHRAE 90.1-2022 Appendix J curves were examined and REJECTED** (`datasets/CodeCompliantEquipment.idf`, PNNL). Newer, exactly unity at the AHRI point, stated valid to 40 °C — but they imply **0.4-0.5 %/K**, i.e. 3 % COP loss from 30 to 36 °C where Carnot loses 21 % and every named machine loses 13-17 %. They are fitted to reproduce rated full-load and IPLV points, and the IPLV condenser schedule runs *downward* with load, so above 30 °C they are unconstrained by data. **A stated validity range is not a fitted range.**
9. **The optimiser will exploit a correlation outside its fitted box.** With the new curves it drove the fan to the grid floor in 4 of 5 conditions, putting entering condenser water at 36.5-40.5 °C — outside the fit — and booked a false **20.41 %** water saving that would have flipped a failed gate to passed. The entering-condenser-water window is now a hard constraint; it is also the machine's permitted range, since below it head pressure collapses and oil return fails, and above it the machine trips on high head. 1,840 of 6,307 candidate points are now rejected rather than extrapolated.
10. **New result: in Gulf summer the binding limit on fan speed is the CHILLER**, not tower physics and not chemistry. All four summer optima sit at 33.9-34.7 °C, hard against the 35 °C ceiling.
11. **A numerical defect sitting directly on the reported number.** The condenser duty fixed point was solved by 6 steps of successive substitution at 5 mK. The map contracts at ~0.5 per step, so ~26 steps are needed — and every grid point was seeded from ONE nearby solve, so the baseline came out accurate and the optimum did not. **Evaporation moved 5.199 → 5.396 kg/s (3.8 %) on the choice of seed alone**, an order of magnitude larger than the margin the water gate was failing by. Now Aitken delta-squared with a bracketed Brent fallback; 360/360 converge to 1e-5 K, and the two solvers agree to the second decimal place.
7. **Fill drift.** The identified fill coefficient moves **16 % across campaigns spanning 2019–2023** (21 % before the calibration was re-run at the site pressure, defect 79). Periodic recalibration is a functional requirement, not an upsell. Kloppers (2003) explicitly did not study fill ageing.
8. **Uncertainty.** Model error is **2.56× the propagated measurement uncertainty** — a negative result, reported. It was 2.82× at sea-level pressure (defect 79) and 2.48× on the 50-row holdout, before defect 51 de-duplicated it. ~30 % is fill drift, ~70 % residual.

---

## Flags closed this session, with the evidence

1. **Chiller coefficients** — were untraced. Now **York YT 1758 kW / 6.28 COP / inlet vanes**, EnergyPlus `datasets/Chillers.idf` (CoolTools). Its reference point IS the AHRI 550/590 point and its curves are fitted to 35 C entering condenser water. `[C]` The Gemini deep-research report returned NULL on this; the coefficients ship inside EnergyPlus.
   **Rejected, and worth keeping:** ASHRAE 90.1-2022 Appendix J curves. Newer, exactly unity at the AHRI point, stated valid to 40 C — and they imply **0.4-0.5 %/K** where Carnot loses 21 % and every named machine loses 13-17 % over 30->36 C. They are fitted to IPLV points whose condenser schedule runs *downward* with load, so above 30 C they are unconstrained by data. **A stated validity range is not a fitted range.**

2. **Discharge TDS cap** — was an assumed 3,000 mg/L that contradicted observed practice. Resolved against the primary regulation, **RCER-2015 Vol. I** (Royal Commission for Jubail and Yanbu): `[C]`
   - Table 3B, discharge to the central wastewater treatment facilities: TDS **2,000 mg/L Jubail / 2,500 Yanbu**, chloride 1,000/400, sulfate 800/400
   - Table 3C, **direct discharge to coastal waters including the seawater cooling return: NO TDS LIMIT** (physical parameters are floating particles and temperature only)
   - Table 3D, irrigation: TDS 2,000 max, 1,750 monthly average

   So a TDS cap is **a property of the discharge route, not of the loop.** On 1,500 mg/L makeup a sewer cap allows 1.33 cycles, which would forbid evaporative cooling on reclaimed water outright — plants run 3.5-5.0, so they are not discharging there. Now modelled as `chemistry.DISCHARGE_TDS_CAPS` keyed by route, defaulting to `coastal_outfall` (no cap).

3. **Drift eliminator rate** — `drift_fraction=0.0005` was the modern spec **0.0005 %** with the percent sign dropped, i.e. 100x too much drift. Same defect class as the fan correlation in the wrong unit. Corrected to `1e-5`. `[C]` Makeup water is **provably unaffected** (drift cancels out of `makeup = evap + drift + blowdown` while blowdown stays positive, verified numerically: 25.584 and 22.386 m3/h before and after). What was wrong is the reported **blowdown**, 27 % low at seven cycles — the number a discharge permit is written against. It appears in no results artefact, so no published figure moves.

4. **Duty fixed-point convergence** — six substitution steps at 5e-3 K was both unconverged and **seed-dependent**. Evaporation moved 5.199 -> 5.396 kg/s (3.8 %) on the choice of seed alone, an order of magnitude larger than the margin the water gate was failing by, and biased because every grid point was seeded from one nearby solve. Now Aitken delta-squared with a bracketed Brent fallback: **0 of 360 non-converged**, and the two solvers agree on the gates to two decimals.

5. **Chiller validity envelope** — the optimiser was driving the fan to its lower bound, putting entering condenser water at 36.5-40.5 C, outside the fitted range, and collecting a **false 20.41 % water saving** from the extrapolation. The envelope is now a hard constraint (it is also the machine's permitted ECWT window). **1,840 of 6,307** candidate points are now rejected rather than extrapolated.

6. **PINN surrogate — three defects, then four of FIVE pre-registered gates were scored and the fifth was not.** `src/pinn.py`, thresholds fixed and printed before training. **P2 (holdout outlet MAE ≤ 0.60 K) was registered and never computed**, so `results/pinn.json` has no entry for it and the consistency test passed over it vacuously; an independent audit reconstructed the checkpoint and measured **0.627 K — a FAIL — on the inherited 50-row holdout (defect 71)**. The code now computes P2 against the 32-row de-duplicated holdout but has not been run, because the checkpoint is not in the repository. Separately, **P3's sampler never filters on wet bulb**: 51.9 % of its points lie outside the 24–31 °C band the gate is written against (defect 72). Until `src/pinn.py` is re-run, say "four of five gates scored, and the fifth was not".

   | Gate | Threshold | Result | |
   |---|---|---|---|
   | P1 fidelity to core, Tout MAE | <= 0.10 K | **0.022 K** | PASS |
   | P1 fidelity to core, evaporation MAPE | <= 1.0 % | **0.964 %** | PASS |
   | P3 admissibility, Gulf extrapolation band | 0 of 5,000 | **0 of 5,000** | PASS |
   | P4 speed-up over the core | >= 500x | **101,802x** | PASS |

   141 ms per point for the core, 1.38 us for the surrogate. Zero violations on every individual constraint, at Gulf wet-bulbs the training data never reached.

   The three defects, all encoding errors rather than training failures:
   - physics loss stuck at 57.7 because **42 % of collocation points had inlet water below the wet bulb**, demanding `T_wo >= T_wb` and `T_wo <= T_wi` at once. The sampler was wrong, not the network.
   - evaporation at **32.9 % MAPE**: trained unnormalised at order 1e-2 kg/s against a normalised temperature target, so the head got almost no gradient.
   - normalising made it **worse, 69.4 %**: the head was `softplus(x)*sigma + mu`, range [mean, inf), which cannot represent the **60 %** of points below the mean. A positive quantity needs [0, inf).

   No threshold was moved. Each failure was traced to a defect, the defect was fixed, and the run was re-scored.

---

## Where the value actually comes from

Splitting the annual money saved across levers, at published tariffs: `[C]`

```
water        48.2 %   of the saving   (11,809 m3/yr, $36,726)
energy       53.1 %                   (547 MWh/yr,   $40,498)
acid etc     -1.3 %   the optimiser SPENDS more on acid to buy cycles
total                                 ($76,236/yr at a 10 MW plant)
```

Computed from `results/annual_dhahran.json` bins at the tariffs in
`controller_summary.json`. Recompute it there rather than carrying it by hand;
this figure had no artefact behind it until 4 Sep and went stale twice.

**The split has crossed over, and this matters commercially.** It was 66.0 / 35.4
before defect 11 and 56.0 / 45.3 after it. Defect 16 gave the machine back the two
Gulf-summer conditions it could not previously serve, and **energy is now the
majority term at 53.1 %.** That points the money at the half of the product that
`docs/prior_art_esc.md` shows is already prior art seven times over, and it is the
strongest single argument for repositioning as a constraint service rather than as
a rival optimiser. It is a founder decision and it is now overdue.

Energy is the majority term in Gulf winter (74 % of that condition's saving) and the minority in summer, where the chiller envelope caps how far the fan can be backed off. Both terms are in the objective; neither dominates everywhere. That is the whole argument for optimising them together.

---

## Data and sources

- **Validation data:** Zenodo 10806201 (Plataforma Solar de Almería), MD5 `ac94e0076a9217b58e032a2545bf9fc4`, CC BY 4.0, 165 rows of which **147 are distinct measurements** — the Exp3 file repeats Exp1 rows 0–16 exactly (defect 51). **Limitation:** its summer wet-bulb tops at 21.9 °C; Gulf design is 30.3 °C.
- **Makeup water:** measured Saudi Aramco reclaimed-water analysis, Badruzzaman et al. (2022), *Water Resources and Industry* 28:100188.
- **Silica:** Al-Mutaz & Al-Anezi (2004), King Saud University / Riyadh Water Treatment Project.
- **Tariffs (published, not assumed):** electricity $0.074/kWh; water **$3.11/m³ avoided** (Marafiq/RCJY: process water SAR 8.04 + industrial wastewater SAR 3.64); acid $0.19/kg. **No Saudi time-of-use tariff exists** — never claim peak-shifting.
- 22+ PDFs in `sources/`, extracted to `sources_text/`. Four Gemini deep-research reports on the Desktop.

---

## Code map

```
src/psychro.py        ASHRAE psychrometrics, in-house (no CoolProp on py3.14)
src/tower.py          Poppe/Merkel, fixed-step RK4, fogged-air branch
src/chemistry.py      speciation, per-mineral eval points, Mg-silica rules, brucite
src/water_activity.py salinity coupling
src/controller.py     bi-quadratic chiller, fan affinity, optimiser
src/calibrate.py      gates V1, V2 (pre-registered thresholds)
src/run_controller.py gates V3, V5, V5b
src/mg_silicate_envelope.py  gate V6
src/uncertainty.py    Monte Carlo measurement-uncertainty propagation
src/drift.py          fill drift vs model deficiency
src/fill_law.py       model selection with extrapolation check
src/brand.py          Furqan / Mizan names, taglines, meanings -- one source
src/pinn.py           physics-informed surrogate + its own pre-registered gates
src/audit.py          consistency audit -- run it before shipping anything
src/export_matlab_cases.py  writes the case file the MATLAB twin is scored on

matlab/README.md              START HERE for a non-technical reader
matlab/mizan_demo.m           one Gulf day in plain English, no Simulink
matlab/mizan_verify.m         MATLAB twin vs the Python core, gates in advance
matlab/mizan_simulate.m       runs the Simulink model and explains it
matlab/build_mizan_model.m    builds mizan_plant.slx from text, not a binary
matlab/mizan_control_design.m Curve Fitting / System ID / Control / MPC / Optim
matlab/mizan_pinn.m           the surrogate in Deep Learning Toolbox
matlab/+mizan/                the physics, one function per file
modelica/MizanLoop.mo         the OpenModelica leg -- written, NOT yet run
src/run_modelica.py           detects OpenModelica and says what is missing
src/make_figures.py   ALL figures, report + slide variants (replaces make_figure*.py)
src/make_report.py    results -> docs/poc_report.md
src/make_latex.py     markdown -> XeLaTeX -> submission PDFs (Times New Roman, 12 pt)
src/make_pdf.py       superseded fpdf2 route, kept for reference
src/make_deck.py
src/build_deck.js     pptxgenjs DTV deck
```

Reproduce: `python src/fetch_zenodo.py && python src/calibrate.py && python src/run_controller.py && python src/make_figures.py && python src/make_report.py && python src/make_latex.py && node src/build_deck.js`

**Before every commit: `python -m pytest` (about 3 s), then `python src/audit.py`.**
The suite was added 7 September 2026 — until then pytest collected **zero**
tests and there was one `assert` in all of `src/`. It pins one test per named
defect, the physical invariants no refactor may break, and pre-registration
integrity — that a threshold is never quietly moved to turn a failure into a
pass. 48 passed, 1 xfailed; the xfail is open defect 17 and is `strict`, so
fixing the water analysis turns the suite red with XPASS as the prompt to close
the defect. See `tests/README.md`.

The audit now runs **65** checks, up from 63. The two new ones derive the total
defect count from the register's own table and cross-check it against every
document that states one — defect 22, which is defects 12, 13 and 21 one more
time: a figure maintained by hand in five documents, stale in all five,
including the co-founder-facing one, which said *"none open"* while the register
declared defect 17 OPEN.

`run_controller.py` now takes roughly 25 minutes rather than 4. The duty fixed point is solved to convergence instead of being truncated at six iterations; that is the cost of the number being right.

---

## Session of 30 Aug 2026, later pass — what changed

**Papers read and cited.** Five external sources now appear in PoC section 14,
and three of them independently confirm central claims:

- **EPRI 3002001276** states that calcium sulphate scale "is not pH sensitive as
  is calcium carbonate scale" (our gypsum-wall argument), that gypsum forms in
  the hot end of exchanger tubes above ~38 C, and that silica "is therefore
  found in cooler areas of the system such as the cooling tower fill" -- which
  is per-mineral temperature routing, stated by an industry authority.
- **SLAC-PUB-6097** (zero-blowdown trial, DOE-funded) measured cycles of
  concentration five different ways in ONE sample: 19 (alkalinity), 20 (calcium),
  23 (silica), 43 (magnesium), 50 (sulfate). **A factor of 2.6 on the same
  quantity.** That is the strongest external evidence that a conductivity
  setpoint cannot represent the loop. Also: fill deposit 93 % calcite while the
  heat-transfer surface deposit was 62 % silica/Mg-silicate -- per-location
  speciation observed in the field.
- **KFUPM** (Hasan & Mokheimer) modelled counterflow towers across 42 Saudi
  cities. Useful because it is the host institution's own work.

**A risk we had not modelled, found in the literature.** EPRI warns that raising
cycles reduces corrosion risk ONLY until sulphuric acid is applied, after which
"sulphuric acid replaces protective bicarbonate and carbonate alkalinity with
corrosive sulfate... often rendering the water very corrosive." Our optimiser
raises cycles to 7 AND doses acid. **[SUPERSEDED 12 Sep 2026 -- defect 46 added one; and it shows CYCLES move Larson-Skold by exactly zero, so the acid lever carries the whole exposure.] There was no corrosion term in the
controller.** Now the top laboratory priority and an open item in every document.

**The skin temperature is a hardcoded 8 K and was never computed.**
`chemistry.wall_bulk_delta_t` exists and is never called; `run_controller.py`
never passes `skin_delta_k`. The film calculation gives 2.4-3.7 K clean; 8 K is
fouled. **Re-measured 4 September and the answer reversed** -- the paragraph that
used to stand here said a clean 3 K moved the gypsum wall in from 8 cycles to 7
and made the V5 optimum infeasible, which was true of the van 't Hoff solubility
and is not true of the one adopted in defect 15. `SI_gypsum` now has an interior
minimum at **44.5 C** and the skin sits near 40 C, on the flat bottom of it, so
across the whole band **2.4 K to 8.0 K the wall stays at 7 cycles and the last
feasible count at 6.** The assumption is no longer load-bearing for either
ceiling, and the reported zero saturation violations is no longer conditional on
a fouled condenser. Still worth replacing the literal with a call to
`wall_bulk_delta_t`: an assumption that happens not to bind is still an
assumption. See defect 19 in the register. Gates were NOT rescored.

**A stale figure was withdrawn.** `figs/water_ceiling.png` carried the discredited
9/10-cycle pair and asserted the cost curve turns over. Moved to
`figs/_superseded/` with a README. It was produced by a one-off script never in
`FIGURES`, so it never regenerated when the results changed. **Check any figure
not in the `FIGURES` list before trusting it.**

**Also fixed:** `make_report.py` and `make_deck.py` asserted unconditionally that
the economic ceiling is where cost "turns back up"; both now branch on a
`turns_over` flag as `run_controller.py` already did. Defect register said
"42 checks"; the audit runs 49.

**TRL finding.** DTV's guide runs separate hardware and software tracks. Our PoC
justified "not TRL 4" using the HARDWARE wording. On the SOFTWARE track we meet
three of four TRL 4 criteria already (integration; interoperability, via the
1.4e-5 K MATLAB/Python agreement; relevant environment defined). We still claim
TRL 3 -- performance in the relevant environment is predicted, not tested -- but
we now say so explicitly, which is worth more than the level.

**CV data received** from the founders' own CV PDFs and `people.json` is now
complete. *(Historical, 30 Aug 2026. Other people's contact details removed
from this public file on 19 Sep 2026.)*

**Plain-English write-up** for all three founders:
`docs/ENGINEERING_IN_PLAIN_ENGLISH.md` -- definitions, physics, every result,
every open item, and the ten hardest customer questions with answers.

## Word / PowerPoint submission set — `../DTV_Submission/` (30 Aug 2026)

Built by `docbuild/*.js` (docx + pptxgenjs, house style in `docbuild/style.js`). Every
document is emitted as both `.docx` and `.pdf`. This set replaces the LaTeX PDFs for the
actual application; the LaTeX build is left in place but is now behind.

```
00_Submission_Contents            map of the folder to the form's upload slots
Application_Answers               wording for every free-text field
PoC_Report                        21 pp, 6 figures, all numbers from results/
Commercialisation_and_Budget      pricing, route to market, accounts, budget, kill gates
IP_and_Prior_Art                  stands in for the patent slot -- we hold none
Customer_Development_Plan         stands in for the LOI slot -- we hold none
CV_Furqan_Shakeel / _Damia_Baig / _Muhammad_Ahsan
Pitch_Deck                        15 slides, .pptx and .pdf
```

**Roles as of 30 Aug 2026** (superseded 19 Sep 2026: Mizan is now a solo-founder
company — see "Who and what" above). At the time every document used them
consistently; earlier documents had disagreed with each other:

- **Furqan Shakeel** — Founder & CTO
- **Damia Baig** — Co-founder & CEO
- **Muhammad Ahsan** — Co-founder & Head of Commercial Development

**CV data is complete** (30 Aug 2026). All three CVs generate with no missing
sections. Source of truth is `docbuild/people.json`; the generator omits an empty
section rather than printing a placeholder, so a missing field would show up as
`[still to supply: ...]` in the build log. It currently prints `[complete]` for
all three.

Contact decisions for the 30 Aug submission were settled at the time; the table
that recorded them held other people's phone numbers and has been removed from
this public file (19 Sep 2026). Self-deprecating skill and language
markers were removed from all three CVs (`B2`, `IELTS 6.0`, `German (basic)`).
Levels were NOT inflated: the markers were dropped, and German at basic level was
removed rather than promoted.

The product line is now **"energy-water supervisory controller"** in `src/brand.py`,
not "supervisory controller" — the old wording buried the energy half.

## Deliverables in `submission/` (LaTeX build — superseded)

15 PDFs + `Furqan_Mizan_DTV_Deck.pptx` (**18 slides**). Everything is now built through **XeLaTeX** (`src/make_latex.py`): A4, real Times New Roman, 12 pt, booktabs tables, `placeins` float barriers so a figure can never straddle a page break or drift out of its section. That replaces the fpdf2 route, which had no float model and cut figures at page boundaries.

New slides in the deck: *In service* (how a plant actually uses it, day 0 to closed loop), *A failed gate, diagnosed*, *Coupling, priced* (the chiller envelope), *Market sized from regulators*, and *Venture scale* (what the SAR 200,000 buys, against named KFUPM facilities). Every headline number on a slide is now read from `results/*.json` at build time — they used to be typed in and had gone stale.

Figures are generated in two variants by `src/make_figures.py`: `figs/*.png` for the report (page proportions, source footnote, LaTeX supplies the caption) and `figs/slide/*.png` for the deck (larger type, deck aspect ratio, no embedded title). Neither carries an editorial title inside the image — that was the cause of the double-titled figure slides.

---

## Open items — do not paper over these

| Item | Direction it cuts | State |
|---|---|---|
| Almeria wet-bulb 21.9 C vs Gulf 30.3 C | **AGAINST US, and now quantified** | OPEN on the data, **QUANTIFIED 12 Sep 2026 (defect 48), re-measured 17 Sep (defect 60).** Splitting the Dhahran year at the edge of the test data: the WATER saving is **−3.22 % inside** the validated envelope and **+5.41 % outside** it, so the entire positive annual water figure is carried by the **3,551** hours we have never measured. ENERGY does not reverse so much as fall away: **+8.82 % inside, +0.95 % outside.** The two halves are validated to opposite degrees. The figures as first published were −3.31 / +8.23 / +8.84 / −0.39 % over 3,285 hours; that split classified whole bins by centroid. Lead with energy; treat water as the thesis the pilot tests. Still closed only by KFUPM's humidifying wind tunnel |
| Corrosion, aggressive-anion side | Was absent entirely | **CLOSED 12 Sep 2026 (defect 46).** `src/corrosion.py` — Larson–Skold with its calibration envelope attached, Ryznar, Puckorius, UFC 3-230-13 Table 5-9 coupon bands, chloride pitting. The two levers partition the risk: **acid owns Larson–Skold (cycles move it by exactly zero), cycles own chloride pitting (acid does not touch it)**. On the measured Riyadh water a **316 stainless condenser pits at 1.85 cycles** against a 4.52-cycle scaling ceiling — it binds first, and hardest on the CDU |
| No chemistry ever measured | Was the largest single gap | **CLOSED AS FAR AS ECONOMICS ALLOW, 12 Sep 2026 (defect 47).** Measuring the ions online is **$120–185k/tower against an $89k/yr saving** — the instruments cost more than the thing they optimise, which is why nobody sells this. Instead `src/conductivity.py` checks the assumed composition against the conductivity sensor already on the skid (USGS specific-conductance imbalance). It does not measure ions; it says **when the assumption has stopped being true**, and the sign is diagnostic. Full spec, BOM and cost reality in `docs/instrumentation_spec.md` |
| Model error 2.56x measurement uncertainty (2.82x at sea level, defect 79; 2.48x before defect 51) | Against us | OPEN, reported |
| Water gate missed (10.83 % [SUPERSEDED 10 Sep 2026 -> 6.65 %] vs 15 %) | Against us | **DIAGNOSED** — the threshold required 8.5 cycles and gypsum saturates at 7. Mis-specified, not missed. Stays failed, and it now misses by 4.17 points against 0.17 as originally reported |
| Bi-quadratic chiller coefficients | Unknown | **CLOSED** — York YT 1758 kW / 6.28 COP, EnergyPlus `datasets/Chillers.idf` (CoolTools). Reference point IS the AHRI point; fitted to 35 C |
| Discharge TDS cap | Unknown | **CLOSED** — RCER-2015 Vol. I. Table 3B (sewer) 2,000 mg/L Jubail / 2,500 Yanbu; **Table 3C (coastal outfall, incl. seawater cooling return) has NO TDS limit**; Table 3D (irrigation) 2,000. It is a property of the discharge ROUTE, not the loop |
| Drift eliminator rate | Was wrong | **CLOSED** — was 0.0005 used as a fraction (0.05 %); the spec is 0.0005 **%**. 100x too large. Makeup unaffected (drift cancels while blowdown > 0) but reported blowdown was 27 % low |
| Duty fixed-point convergence | Was wrong | **CLOSED** — 6 substitution steps at 5e-3 K was unconverged AND seed-dependent; evaporation moved 3.8 % on the seed alone. Now Aitken + Brent fallback, 0/360 non-converged |
| Chiller validity envelope | Was being violated | **CLOSED** — the optimiser was leaving the fitted range and booking a false 20.41 % water saving. Envelope now a hard constraint; 1,840 of 6,307 candidate points rejected |
| Mg-silicate SI threshold | Was thought unknown | **CLOSED, 11 Sep 2026 — it was the wrong question.** The deposition mechanism is two-step: brucite Mg(OH)2 precipitates first, then reacts with silica in the boundary layer. So the criterion is on BRUCITE, `pH_bulk > pH_s(brucite at skin)`, which is thermodynamic and needs no empirical threshold. A sepiolite SI is a state, not a criterion. Now ENFORCED in the optimiser (defect 45); the empirical Mg x SiO2 product rule is kept as the cross-check |
| No traction, no LOIs, no patents | Neutral | OPEN — Cohort 1 winners had none either |
| Simscape Fluids | Was blocked | **CLOSED, 11 Sep 2026** — not licensed here (License Manager Error -5) and no longer needed. Replaced by **OpenModelica 1.27.0 + MSL 4.1.0**, which carries the two dynamic models the steady engine structurally cannot give: basin time constant, and the diurnal silica margin that agrees with the Python implementation to better than half a percentage point |

## The MATLAB / Simulink stack, and what it showed

Built and running. Everything uses only toolboxes that check out on this
machine; Simscape **Fluids** does not, and is not used.

**Agreement with the validated Python core**, gates fixed before the first run:

```
outlet water temperature   0.000014 K   <= 0.010 K    PASS
evaporation rate           0.00018 %    <= 0.50 %     PASS
chiller electrical power   0.000000 %   <= 0.10 %     PASS
brucite saturation pH      0.0014       <= 0.005      PASS
```

**The Simulink model** (`mizan_plant.slx`, built by script so it is text):
Simscape thermal network for the loop's 150 t inertia, Stateflow supervisor
(SHADOW -> ADVISORY -> CLOSED LOOP with a hard FALLBACK), MATLAB Function
blocks for the Poppe tower, the named York YT chiller and the brucite limit.
One day in ~90 s. Basin 26.9-32.4 C, skin 38.4-46.2 C, scale limit moving
over pH 8.43-8.89 — **superseded: that band was computed with the brucite enthalpy
pairing corrected on 17 September (defect 57), and the Python engine's limits are
about 0.6 pH units higher at a 45 °C skin. `results/matlab_simulink.json` still
carries the old constant and has not been regenerated** — **11.1 of 24 hours above
it** with both plant instruments
flat. Matches `mizan_demo.m`, which gets there with no Simulink at all.

**Five toolboxes, five real jobs** (`mizan_control_design.m`):
Curve Fitting gives the fill law a 95 % CI of [1.1642, 1.2457] on c, so the 16 %
campaign drift is wider than one campaign's interval and therefore physical.
System Identification measures tau = 529 s at 99.9 % fit against 314 s from
inventory alone -- the 1.7x gap is the condenser feedback. (Re-run 21 Oct 2026
on the site-pressure fill law, defect 79; at sea level it was [1.2312, 1.3170],
21 % and 513 s.) Control System
gives a PI at 60 deg phase margin. MPC carries the chiller's 35 C ceiling
as a HARD constraint. Optimization finds a better point but is **about 9x SLOWER**
against the exact physics -- reported as it came out, and it is the argument
for the surrogate rather than against it.

**Three more defects found, none of them physics errors:**

1. The Simscape temperature sensor reads **Kelvin**; the first run treated it
   as Celsius. The chemistry was asked for a saturation pH at 341 C and the
   chiller reported itself out of envelope all day. Both refused. Fourth unit
   defect in this project, fourth caught the same way.
2. The heat-flow **sign was inverted**: +1000 kW into a 150 t mass for 600 s
   gave -0.956 K. Right magnitude, wrong direction -- the signature of a sign
   convention, settled by pushing a known heat flow into a known mass.
3. An **algebraic loop**: Simulink refused a model where the controller acted
   on a measurement it was causing in the same instant. It was right to.

Two methodological notes from the identification: identify a **settled**
plant (stepping one still coming off its initial condition returned a time
constant of 1.9e17 s at an 11 % fit), and give the estimator a pre-step
baseline.

**OpenModelica** is written (`modelica/MizanLoop.mo`) but **not installed**,
so it has not run and makes no claim. It stays the destination because the
LBNL Buildings library ships the same CoolTools chiller data the Python core
uses -- one dataset instead of two.

**`python src/audit.py`** runs 34 consistency checks across code, results and
documents and must pass before anything ships.

---

## Real Dhahran weather arrived, and it changed two things

A TMYx file for **station 404160, Dhahran-Abdulaziz AB, 2011-2025** (8,760
hourly rows) is now in the package. `python src/tmy.py <path>` parses it.

**1. The psychrometrics are now independently validated.** The EPW header
carries the **2025 ASHRAE Handbook design conditions** for the same station,
computed by ASHRAE from the same hours by their own method. Recomputing them
from the hourly file with our own in-house code:

```
                 ASHRAE 2025     ours      diff
0.4 % wet-bulb      31.4 C      31.34 C   -0.06 K
1.0 % wet-bulb      30.5 C      30.45 C   -0.05 K
2.0 % wet-bulb      29.6 C      29.69 C   +0.09 K
worst over six design percentiles: 0.20 K
```

Neither side was fitted to the other. Until now every gate tested the tower
model and the psychrometrics *together*, so an error in one could have been
absorbed by the other. That is no longer possible: the psychrometric layer is
correct on its own.

It also **sources a number the package had been asserting**. Gulf design
wet-bulb was quoted as 30.3 C from nowhere. ASHRAE 2025 gives **30.5 C at
1 % and 31.4 C at 0.4 %** for Dhahran. Close, but now cited. `[C]`

**2. The largest open item now has a number on it.** "Almeria tops out at
21.9 C wet-bulb and the Gulf is hotter" was carried qualitatively for the
whole project. With an hourly year:

```
40.5 % of a Dhahran year (3,551 of 8,760 hours) is above 21.9 C wet-bulb
84 % of September hours
annual max wet-bulb 34.6 C
```

**Two fifths of the operating year is outside the validated envelope.** That
is a much sharper statement of the risk than the package had before, and it
cuts against us. It is exactly what the KFUPM humidifying wind tunnel is for,
and it is now the strongest possible justification for asking for that rig.

---

## The annual figure, and an uncomfortable one

`python src/annual.py` bins the TMY year by wet-bulb and runs the controller
at each bin centroid, weighting by hours actually spent there. This was
attempted as **option C** in the revision memo -- the hope being that an
honest weighting might help the failed V5 gate.

**It does the opposite.**

```
five-condition unweighted mean (what gate V5 scores) : 10.83 % [SUPERSEDED 10 Sep 2026 -> 6.65 %] water
hours-weighted annual, real Dhahran year             : 8.42 % water
                                                       -2.41 points
ratio of annual totals -- THE FIGURE TO QUOTE        : 8.81 % water
```

The saving is still larger when it is hot -- 6.0 to 8.6 % across the cooler half of
the year, 5.6 to 14.0 % across the hotter half -- and the five hand-picked
conditions were four summer and one winter. **The gate's metric is flattering the
product by 2.41 points**, up from 1.10 before defects 15 and 16, so the case for
quoting the annual figure rather than the gate figure is stronger than ever.

Two consequences, and neither is optional:

1. **Quote 8.8 % [SUPERSEDED 10 Sep 2026 -> 2.72 %] annually to customers, not 10.83 % [SUPERSEDED 10 Sep 2026 -> 6.65 %].** The gate figure
   belongs only to the specific five-condition comparison it was computed
   for and should not travel outside it. Note there are TWO annual numbers:
   the hours-weighted mean of ratios (8.42 %) and the ratio of hour-weighted
   totals (8.81 %). `annual_dhahran.json`'s own `weighting_note` says the
   second is the one to quote outside the repository. The full outward-facing
   set is **8.8 % [SUPERSEDED 10 Sep 2026 -> 2.72 %] water, 6.4 % [SUPERSEDED 10 Sep 2026 -> 3.77 %] cost, 5.4 % [SUPERSEDED 10 Sep 2026 -> 4.33 %] electrical energy**.
2. Option C is dead as a route to a passing gate. It was the only revision
   that was real work rather than re-labelling, and the work came back
   against us.

Only **59.5 %** of the year, counted hour by hour, is inside the validated
wet-bulb envelope, so **40.5 %** of even this number rests on extrapolation —
24.3 % on Dhahran station humidity. The 62.5 / 37.5 split this line used to
carry was a bin count and is superseded by defect 60.

---

## One decision is waiting for you

`docs/threshold_revision_memo.md` (and its PDF). Two gates fail, neither can
be made to pass by better modelling, and the memo sets out what a defensible
revision would look like with all the numbers worked out. **Nothing has been
applied** -- the package reports both as failed, and `src/audit.py` will fail
if the pre-registered 15 % threshold is changed without the memo being
updated to say so.

The thing that had not been looked at until now: **four of the five V5
conditions clear 15 % on their own** (18.37, 16.34, 15.56, 15.45 %). The gate
fails on the unweighted MEAN, dragged down by Gulf winter at 8.45 % -- where
the optimiser correctly trades water for energy, because energy is 74 % of
that condition's saving in winter.

The recommendation in the memo is to leave both failed, and it gives three
reasons. The short one: DTV screens a maturity gate first, and two diagnosed
failures with untouched thresholds are better evidence of a working method
than six passes.

---

## Next actions, in order

1. ~~Chiller coefficients~~ **DONE** — see finding 6.
2. ~~Simulink without Simscape Fluids~~ **DONE — OpenModelica, see below.** Licence *checkouts* on this machine: Simulink OK, Simscape (base) OK, Stateflow OK, MPC Toolbox OK, System Identification OK, Optimization OK, Curve Fitting OK, Simulink Control Design OK, **Deep Learning OK**, Parallel Computing OK, MATLAB Coder OK, Simulink Compiler OK. **Simscape Fluids FAILS — License Manager Error -5, installed but not licensed** (`ver` lists installed products, not licensed ones); Simscape Electrical / Driveline / Multibody and Embedded Coder also fail.

   **Recommended replacement: OpenModelica + the LBNL Modelica Buildings Library.** Free, BSD, and it contains exactly the components needed — `Buildings.Fluid.HeatExchangers.CoolingTowers.Merkel` and `Buildings.Fluid.Chillers.ElectricEIR`. The detail that decides it: the library ships the **same CoolTools chiller curve data we are already using** (`ElectricEIRChiller_York_YT_1055kW` is in it), so the Modelica plant and the Python core would be driven by one chiller dataset rather than two.

   Two coupling routes, in order of preference:
   - **(a) OMMatlab** — MATLAB drives the OpenModelica model directly. No FMU, no import block, nothing extra to license. Preferred.
   - **(b) FMU** — export FMI 2.0 Co-Simulation from OpenModelica and import into Simulink. **Checked: base Simulink here has no FMU Import block** (it is not in `simulink/User-Defined Functions`). Needs the free **FMI Kit for Simulink** (Modelon/Dassault). OpenModelica FMUs are known to need the OM `bin` directory on PATH before MATLAB starts.

   **DONE, 11 September 2026.** OpenModelica 1.27.0 with MSL 4.1.0 is installed and
   driven from `.mos` scripts through `omc.exe`; `modelica/README.md` has the run
   lines. Two models exist and both answer a question the steady-state engine
   structurally cannot:

   - `modelica/TowerBasin.mo` — the basin's own time constant, V/(B+D), about
     **thirteen hours** on a 50 m³ basin at five cycles.
   - `modelica/TowerSilicaDynamics.mo` — **the two timescales are the wrong way
     round.** Amorphous silica is prograde, so its solubility falls as the basin
     cools overnight and the *ceiling* moves on a twelve-hour period, while the
     *concentration* that must respect it can only move on half a week. A
     setpoint placed at the limit computed for mean conditions is therefore
     exceeded every night and no blowdown policy can prevent it. The model
     returns the margin a real supervisory controller must carry, and it agrees
     with `chemistry.diurnal_silica_margin()` to better than half a percentage
     point — two independent implementations, one in Python and one in Modelica.

   That margin is now **enforced** rather than merely computed
   (`limits_with_diurnal_margin`, defect 37); it costs about 0.3 cycles.

   Build products are gitignored. The HIL demo is still V6 — drive a load
   transient and show the brucite criterion crossing in real time while pH and
   conductivity stay flat.

3. **PINN surrogate — `src/pinn.py` exists and runs.** Gates pre-registered before training, same discipline as V1/V2/V5. Purpose: (a) a differentiable, ~1000x faster stand-in so the grid search can become gradient-based MPC on edge hardware, and (b) the only honest thing that can be said about Gulf wet-bulb before the KFUPM rig exists — the physics loss is evaluated at collocation points at 30 C wet-bulb *where there is no data*, enforcing the inequalities thermodynamics guarantees everywhere: cannot cool below wet-bulb, more air cannot warm the water, hotter inlet cannot cool the outlet, outlet cannot exceed inlet. It is **never** the authority on a safety limit and is **forbidden from the chemistry** — speciation is algebraic thermodynamics and must stay exactly computable.

4. **3D CAD via MCP, for CFD later.** FreeCAD is the realistic option: free, scriptable, several MCP servers exist, exports STEP/STL, and one of them ships OpenFOAM/FluidX3D hooks. Nothing installed yet. The engineering reason to want it: parametric condenser-tube and sensor-skid geometry -> STEP -> OpenFOAM boundary-layer CFD would let the **skin-temperature rise** be confirmed for a specific site. **[SUPERSEDED 12 Sep 2026 -- defect 44.]** It is no longer assumed and no longer the least-defended input: `chemistry.skin_temperature_rise()` derives it as q''*(1/h_i + R_f) against published fouling allowances, giving 7.45 K at the TEMA treated-cooling-tower value -- which is where the 8 K came from all along. And it is not load-bearing: the ceiling moves 4.92 to 4.56 cycles across the ENTIRE clean-to-fouled range, 0.055 cycles per kelvin. CFD would now be confirmation, not foundation.

5. **Customer interviews.** Four logged against a pre-registered gate of fifteen by 15 September, so this is behind and it is the binding constraint on the DTV form's mandatory interview-count field. Two are Gulf district cooling conversations reached cold on LinkedIn, at the same operator and independent of each other; two are Pakistani industrial contacts whose names the founder still has to fill in. The roster is in `results/interviews.csv`, which is gitignored because it names real people and this repository is public. **The finding so far cuts both ways.** Nobody analyses the deposit, which is the blind spot the product claims exists. But the deposit was then described as dark brown and black, and neither calcite nor gypsum is dark, so the model may be computing a minority phase. That is recorded as evidence against, not explained away. The DTV form has a mandatory interview-count field. Kit in `docs/linkedin_outreach.md`; figure `figs/silica_seasonal.png`. One question above all: *"What is your current cycles-of-concentration setpoint, and what set it?"*
6. **CV gaps** — education and experience rows for the founder.

---

## How to work on this

Pre-register thresholds before fitting; report failures as failures. When a gate fails, **check for a unit or scaling defect before concluding the model is inadequate** — three of the four biggest corrections in this project were exactly that. Prefer first-principles models with few parameters precisely because they cannot absorb a bad input and fail loudly instead. Never invent a citation or a coefficient; tag `[C]` / `[A]` / `[VERIFY]`. If a computed number contradicts observed industry practice, **the number is probably wrong** — say so rather than shipping it.
