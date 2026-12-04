# Raw EIA inputs (not committed)

Download from EIA and place here:

| File | Source |
| --- | --- |
| `december_generator2025.xlsx` (or a newer month) | EIA-860M, https://www.eia.gov/electricity/data/eia860m/ |
| `3_1_Generator_Y2025.xlsx` | EIA-860 annual zip, https://www.eia.gov/electricity/data/eia860/ |

Then run `python scripts/build.py --eia860m data/raw/december_generator2025.xlsx --eia860 data/raw/3_1_Generator_Y2025.xlsx`.
