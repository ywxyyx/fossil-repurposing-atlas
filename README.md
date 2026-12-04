# Fossil Repurposing Atlas

An interactive map and dataset of U.S. fossil power plants by **Fuel + Prime Mover (PM)** class, their retirement outlook (economic/technical lifespan), and the evidence of repurposing at each site: energy storage, clean generation, and fuel and carbon conversion.

It covers every plant with at least one generator in 11 classes, operating as of December 2025 or retired since 2002:

| Fuel | Steam turbine (ST) | CC steam (CA) | CC gas turbine (CT) | Simple-cycle GT | Recip. engine (IC) |
| --- | --- | --- | --- | --- | --- |
| Natural gas (NG) | NGST | NGCA | NGCT | NGGT | NGIC |
| Bituminous coal (BIT) | BITST | | | | |
| Subbituminous coal (SUB) | SUBST | | | | |
| Lignite (LIG) | LIGST | | | | |
| Distillate fuel oil (DFO) | DFOST | | | DFOGT | DFOIC |

Current build: 3,908 plants, 15,447 generators, 29 documented repurposing projects, 597 plants with automatically detected on-site signals.

## Repository layout

```
config/lifespans.csv                 class lifespans (years) used for expected retirement
data/raw/                            EIA-860 / EIA-860M workbooks (not committed; see README there)
data/curated/repurposing_cases.csv   documented repurposing projects with source URLs
data/processed/units.csv             generator-level output, incl. expected retirement year and basis
data/processed/plants.csv            plant-level output: status, dominant class, detected signals
scripts/build.py                     the pipeline: raw EIA -> processed CSVs -> web data
docs/                                the static web map (GitHub Pages serves this folder)
literature/                          literature review of repurposing pathways by Fuel + PM
```

## Quick start

```bash
pip install -r requirements.txt
# put the EIA files in data/raw/ (see data/raw/README.md), then:
python scripts/build.py \
  --eia860m data/raw/december_generator2025.xlsx \
  --eia860  data/raw/3_1_Generator_Y2025.xlsx
# preview the site locally
python -m http.server -d docs 8000   # open http://localhost:8000
```

To publish the map, enable **GitHub Pages** (Settings → Pages → Deploy from branch → `main` / `/docs`).

## Method

**Class.** Energy Source 1 + Prime Mover code from EIA-860M. A plant is coloured on the map by the class with the most nameplate MW; every unit is kept in the data.

**Expected retirement.** For each operating unit: the planned retirement year the owner reported to EIA-860M if there is one (`basis = reported`); otherwise operating year + class lifespan from `config/lifespans.csv`, rounded (`basis = lifespan`). Units whose lifespan year is 2025 or earlier are flagged `past_lifespan`. Classes with a blank lifespan (currently DFOGT, DFOIC) get `basis = none` when no date is reported. Edit the CSV and re-run the build to change assumptions.

**Repurposing evidence**, two tiers:

1. *Documented projects*: curated from literature, agency reports and news, one row per project in `data/curated/repurposing_cases.csv`, each with a source URL. Add rows to extend it.
2. *EIA on-site signals* (automatic): battery, solar, wind, flywheel, compressed-air, fuel-cell or nuclear units at the same plant ID or a separate EIA plant within 1.5 km; gas units added at or after a coal retirement; coal units now reported as gas steam (conversion); planned fuel conversions; reported carbon capture.

## Limitations

- Proximity signals show co-location, not proof that the same interconnection is reused; dense urban areas can give false positives.
- EIA does not track synchronous-condenser conversions or thermal-storage repowering, so those appear only as documented projects.
- Puerto Rico and other territories are outside EIA-860.
- Residual fuel oil (RFO), waste coal, and single-shaft combined cycle (CS) are excluded from the 11 classes.
- Plants retired before 2002 are not in EIA-860M's Retired sheet.

## Data sources

- U.S. Energy Information Administration, Form EIA-860 (2025) and EIA-860M (December 2025). Public domain.
- State boundaries: [us-atlas](https://github.com/topojson/us-atlas) (U.S. Census Bureau cartographic boundaries).
- Documented projects: see `source_url` in `data/curated/repurposing_cases.csv` and the references in `literature/`.

## License

Code under the MIT License (see `LICENSE`). EIA data are public domain; curated project records cite their original sources.
