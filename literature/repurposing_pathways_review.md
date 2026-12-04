# Repurposing Pathways for Fossil Power Plants by Fuel + Prime Mover

Dec 3, 2026 · Wenxin Yang

## 1. Scope, taxonomy and method

The prime mover, not the fuel alone, decides which plant components survive retirement and therefore which repurposing pathways are realistic. A coal steam unit keeps a reusable steam turbine-generator and heat-rejection system; a simple-cycle gas turbine keeps mainly a fast-start interconnection and a rotating generator; a diesel engine keeps little beyond the site and grid tie.

The review uses the 11 Fuel + Prime Mover (PM) classes from the U.S. EIA-860/923 coding scheme:

| Code | Fuel | Prime mover | Typical role |
| --- | --- | --- | --- |
| NGST | Natural gas | Steam turbine (boiler) | Legacy baseload/cycling, often 1950s–1970s units or coal-to-gas conversions |
| NGCA | Natural gas | Steam part of combined cycle | Heat-recovery steam generator (HRSG) + steam turbine |
| NGCT | Natural gas | Combustion-turbine part of combined cycle | Gas turbine feeding the HRSG |
| NGGT | Natural gas | Simple-cycle combustion (gas) turbine | Peaker, fast ramping |
| NGIC | Natural gas | Internal combustion (reciprocating) engine | Flexible peaker, CHP, microgrids |
| BITST | Bituminous coal | Steam turbine | Eastern U.S. pulverized-coal units |
| SUBST | Subbituminous coal | Steam turbine | Powder River Basin–fired units, mostly Western/Midwest |
| LIGST | Lignite | Steam turbine | Mine-mouth units (Texas, North Dakota, Louisiana, Germany, Australia) |
| DFOST | Distillate fuel oil | Steam turbine | Oil-fired steam units, many on islands and in the Northeast |
| DFOGT | Distillate fuel oil | Simple-cycle combustion turbine | Black-start and reserve peakers |
| DFOIC | Distillate fuel oil | Reciprocating engine | Remote, island and backup generation |

Pathways are grouped into three families, as in the brief: (a) energy storage, (b) clean energy generation, and (c) fuel and carbon conversion. Grid services that reuse the generator without fuel (synchronous condensers) are reported under clean generation because they support renewable integration.

Sources span peer-reviewed literature, agency and lab reports (DOE, NREL, ANL, INL, EPRI, IEA, Agora, RMI, Global Energy Monitor), and company/press announcements of real projects up to December 2026. Maturity is marked as *Commercial* (operating units), *Demonstration* (pilot or first-of-a-kind under construction), or *Concept* (studies only).

## 2. Cross-cutting framework: what survives, and when it retires

The interconnection is the single most valuable surviving asset for every Fuel + PM class; the thermal and rotating equipment adds value only for steam-cycle classes (ST, CA). This split explains most of the pathway differences in Sections 4–9.

### 2.1 Reusable asset layers by prime mover

| Asset layer | Steam turbine (BITST, SUBST, LIGST, NGST, DFOST) | Combined cycle (NGCA + NGCT) | Simple-cycle GT (NGGT, DFOGT) | Recip. engine (NGIC, DFOIC) |
| --- | --- | --- | --- | --- |
| Grid interconnection + substation | Large (100–1,300 MW), high value | Large (200–1,500 MW) | Medium (50–500 MW), sized for peaks | Small (1–200 MW) |
| Steam turbine-generator, condenser | Reusable for thermal storage, nuclear steam, biomass | HRSG + ST reusable with new heat source | None | None |
| Synchronous generator (rotating) | Synchronous condenser candidate | Synchronous condenser candidate (both CT and ST generators) | Synchronous condenser via clutch | Rarely; small units |
| Cooling water rights + intake | Major asset (nuclear, electrolysis, data centers) | Moderate | Minimal | Minimal |
| Fuel handling (coal yard, rail, oil tanks, gas lateral) | Coal yard → storage/solar land; rail → biomass logistics | Gas lateral → H2/RNG blending | Gas/oil supply → H2, renewable diesel | Gas/oil supply → RNG, renewable diesel |
| Land, permits, workforce | Large brownfield, often with ash ponds to remediate | Compact | Compact | Very compact, often island/remote |

Key sources: the [DOE/INL coal-to-nuclear study](https://www.osti.gov/biblio/1886660) estimates 15–35% construction-cost savings from reusing land, grid connection and buildings; [RMI's Clean Repowering](https://rmi.org/insight/clean-repowering) analysis finds about 250 GW of U.S. potential to add solar, wind or storage at existing fossil interconnections; [POWER (2025)](https://www.powermag.com/retired-and-retiring-coal-plants-offer-the-grids-fastest-path-to-new-capacity/) notes more than 100 U.S. coal plants were converted to or replaced by gas in 2011–2019, usually reusing the boiler and steam turbine.

### 2.2 Regulatory enablers for interconnection reuse

- **FERC Order 845 (2018) – Surplus Interconnection Service (SIS):** lets a new resource use the unused part of an existing point of interconnection without a full study. Storage added to a peaker is the typical use case.
- **PJM Replacement Generation Interconnection Service:** FERC accepted in 2025–26 an expedited queue that transfers Capacity Interconnection Rights from a deactivating unit to a replacement at the same substation and voltage, capped at the old unit's output ([PJM Inside Lines](https://insidelines.pjm.com/ferc-approves-streamlined-process-to-replace-retiring-facilities/)).
- **Energy-community incentives:** IRA bonus credits and the DOE Energy Infrastructure Reinvestment (EIR, §1706) loan program targeted fossil sites; their scope was narrowed by 2025 federal legislation, so current eligibility should be checked case by case.

### 2.3 Economic versus technical lifespan

- **Coal ST:** U.S. coal capacity retired since 2002 had a capacity-weighted average age of about 50 years ([EIA, 2021](https://www.eia.gov/todayinenergy/detail.php?id=50658)); retirements are driven mainly by gas prices, environmental retrofit costs (MATS, ELG, CCR) and utilization, not by physical failure. Davis, Holladay & Sims ([NBER, 2022](https://www.journals.uchicago.edu/doi/10.1086/717217)) estimate a $20/MWh subsidy extends average life by about 6 years and a $51/t carbon tax brings retirement forward by about 2 years.
- **NGST:** capacity-weighted average age about 45 years versus a typical retirement age of about 43 years ([POWER](https://www.powermag.com/americas-aging-generation-fleet/)) — the class most past its economic life.
- **Oil CT/IC:** average retirement age of about 32 years (same source); oil ST units in MISO average 66 years old.
- **CC and GT:** ageing costs track operating hours and starts rather than calendar age ([EIA/Sargent & Lundy, 2018](https://www.eia.gov/analysis/studies/powerplants/generationcost/pdf/full_report.pdf)). A peaker's technical life is therefore set by cycling, and its economic life by capacity-market revenue.

Implication for modelling: technical lifespan should be parameterised per prime mover by an ageing driver (calendar years for boilers, equivalent operating hours for CC, starts for GT/IC), while economic lifespan should include the option value of the repurposing pathway itself.

## 3. Summary matrix: Fuel + PM × repurposing pathway

Steam-turbine classes can host all three pathway families; gas-turbine and engine classes are effectively limited to storage-on-interconnection, fuel switching and synchronous condensing. Maturity: **C** = commercial, **D** = demonstration/first-of-a-kind, **P** = concept/study only.

| Fuel + PM | Key reusable asset | Energy storage | Clean energy generation | Fuel & carbon conversion | Leading real-world pathway |
| --- | --- | --- | --- | --- | --- |
| BITST | Large interconnection; steam turbine; port/rail; cooling | Li-ion BESS (C); thermal storage via existing ST (D/P); iron-air (D) | Coal-to-nuclear (D); synchronous condenser (C); solar/offshore-wind landing (C); full biomass (C) | Ammonia co-firing 20%→50% (D); biomass + BECCS (C/D); CCS (C, few); H2 hub (D); coal-ash REE (P) | BESS + gas or data-centre redevelopment (U.S.); biomass (UK/NL); ammonia (Japan) |
| SUBST | Interconnection in wind/solar-rich West; steam turbine; water rights | Li-ion BESS (C); iron-air LDES (D); H2 in salt caverns (D) | Coal-to-nuclear (D, Kemmerer); renewables on the interconnection (C); synchronous condenser (C) | H2-capable CC replacement (D, Intermountain); CCS (C, Petra Nova at W.A. Parish); ash REE (P, NETL Gillette) | Renewables + storage on the interconnection (Sherco, Comanche) |
| LIGST | Very large, mine-mouth units; mine land and pit lakes | Giga-scale BESS (C); thermal storage power plant (D/P, StoreToPower); pit-lake pumped hydro (P) | PV/wind on reclaimed mine land (C); floating PV (C); synchronous condenser (C) | CCS (C, Boundary Dam; Tundra pre-FID); H2 hub (D, Boxberg) | Mine-and-site energy parks with giga-batteries (LEAG, Latrobe Valley) |
| NGST | Urban/coastal interconnection; old steam turbine | Standalone BESS (C, Alamitos, Moss Landing, Ravenswood); thermal storage (P) | Hot-windbox repowering to CC (C); synchronous condenser (C); transmission/offshore-wind landing (C) | H2 firing in boiler (D); RNG (C, fuel-limited) | BESS on the site + new CC or peakers |
| NGCA (CC steam side) | HRSG, steam turbine, condenser | Electric-heated TES feeding HRSG/ST (D, concrete/rock pilots) | ST generator to synchronous condenser (C, Killingholme) | Steam for CCS solvent regeneration (D) | Keep running with CCS or TES; condense when GT moves to peaking |
| NGCT (CC gas side) | Advanced-class GT, gas lateral | Co-located BESS via surplus interconnection (C) | GT condensing via clutch (C) | H2 blending to 50% vol (D); 100% H2/NH3 retrofit combustors (D, \~2030); CCS (C/D) | H2 blending + CCS demonstrations |
| NGGT | Fast-start interconnection in load pockets | Full BESS replacement (C); hybrid EGT (C) | Synchronous condenser via clutch (C) | H2 retrofits of aeroderivatives up to 100% (D); NH3 (D); renewable liquids (C) | BESS replacement (NYC, CA, Maine) or hybridisation |
| NGIC | Modular engines, small sites | Engine + BESS hybrid (C) | Solar + storage replacement (C) | H2 25% unmodified (D), 100% H2 engines (D, 2026); biogas/RNG (C); e-methane (P) | Fuel conversion; few retirements yet |
| DFOST | Island/coastal interconnection; tank farms | BESS on the site (C) | Replace boilers with renewable-fuel CTs (C); synchronous condenser (C) | Biodiesel/renewable diesel (C) | Island repowering (Hawaiʻi) |
| DFOGT | Winter-reserve interconnection; tank farms | BESS replacement (C, Puerto Rico); hybrid (C) | Synchronous condenser via clutch (C) | HVO/renewable diesel drop-in (C); H2/NH3 (D) | BESS + renewable liquid fuels; keep fuel-secure capacity |
| DFOIC | Remote/microgrid site | PV/wind + BESS hybrids, flywheels (C) | Renewables with "diesel-off" (C) | Renewable diesel/biodiesel (C); e-fuels (P) | Remote microgrid hybridisation (Alaska) |

Row details and sources are in Sections 4–10.

## 4. Coal steam units: BITST, SUBST, LIGST

Coal steam units have the widest repurposing menu of any class, because the whole Rankine power block (turbine-generator, condenser, cooling, feedwater) can be driven by a new heat source. Coal rank changes the *site* more than the *power block*: lignite units are mine-mouth, remote and large-furnaced; subbituminous units are mostly Powder River Basin–fired in the West and Midwest; bituminous units are concentrated in PJM, the Southeast and import-coal countries.

### 4.1 Pathways for coal steam units

| Family | Pathway | What is reused | Maturity | Key evidence |
| --- | --- | --- | --- | --- |
| Storage | Electrochemical BESS (Li-ion, 2–4 h) on the site | Interconnection, substation, land | Commercial | AES Indiana Petersburg 200 MW/800 MWh BESS opened April 2025 using the coal plant's interconnection ([Energy-Storage.news](https://www.energy-storage.news/aes-opens-200mw-800mwh-bess-at-former-coal-site-in-indiana/)); DTE Trenton Channel \~$500M BESS ([Yahoo/AP](https://au.finance.yahoo.com/news/michigan-utility-replacing-coal-plant-192950758.html)) |
| Storage | Multi-day storage (iron-air) | Interconnection | Demonstration | Xcel/Form Energy 10 MW/1,000 MWh systems at Sherco (MN) and Comanche (CO), DOE LDES award ([DOE fact sheet](https://www.energy.gov/sites/default/files/2024-06/FactSheet_LDESAward_Xcel_6.5.24_v3.pdf)) |
| Storage | Thermal storage power plant / Carnot battery: electric heater or heat pump charges molten salt, sand, rock or concrete; stored heat raises steam for the existing turbine | Steam turbine-generator, condenser, cooling, interconnection | Demonstration (China), concept/FEED elsewhere | DLR/RWE StoreToPower in the Rhenish lignite area ([RWE](https://www.rwe.com/en/press/rwe-power/2019-03-15-liquid-salt-storage-facilities-)); Malta PHES study with Duke Energy ([OSTI final report](https://www.osti.gov/servlets/purl/1874051)); EPRI *Repowering Coal-Fired Power Plants for Bulk Energy Storage* ([EPRI 2023](https://restservice.epri.com/publicdownload/000000003002025590/0/Product)); Ding et al., MIT, TES + data centers ([arXiv](https://arxiv.org/html/2402.09675v1)); Chilean 300 MW case with packed-bed TES (DTU, [pv magazine](https://pv-magazine.com/2023/11/22/pv-driven-carnot-batteries-may-help-convert-coal-power-plants-into-renewable-energy-facilities)); "TES in dirt" (Carnegie, [Findings 2025](https://iro.uiowa.edu/esploro/outputs/journalArticle/Thermal-Energy-Storage-in-Dirt-for/9985113004302771)) |
| Storage | Molten-salt storage coupled to an *operating* coal unit (flexibility retrofit, bridge to full conversion) | Boiler steam, turbine | Commercial in China | CHN Energy Suzhou (Anhui) 1,000 MWh molten-salt system entered operation 2025 ([People's Daily](https://en.people.cn/n3/2025/0911/c98649-20364586.html)); Huaneng Bajiao (Yantai) 50 MW sCO2 + 100 MW molten salt under construction ([SCMP](https://scmp.com/news/china/science/article/3368337/china-breaks-ground-worlds-first-supercritical-co2-and-molten-salt-energy-plant)) |
| Storage | Hydrogen production + geological storage feeding new turbines | Water rights, site, interconnection, transmission (HVDC) | Commissioning | Intermountain (UT): 1,800 MW coal replaced by 840 MW H2-capable CC; ACES Delta 220 MW electrolysis + two salt caverns, \~300 GWh ([DOE LPO](https://www.energy.gov/lpo/advanced-clean-energy-storage); [RBN, 2026](https://rbnenergy.com/daily-posts/analyst-insight/electrolyzers-place-and-operational-aces-delta-project-utah)) |
| Clean generation | Coal-to-nuclear (C2N) | Land, interconnection, cooling water, buildings, workforce; potentially turbine hall for some designs | First project under construction | DOE/INL/ANL/ORNL: 157 retired + 237 operating sites screened; \~80% suitable; 15–35% construction-cost savings ([OSTI](https://www.osti.gov/biblio/1886660)); TerraPower Natrium 345 MWe (500 MWe peak via molten-salt storage) at Kemmerer near PacifiCorp's Naughton coal plant, construction started April 2026 ([ANS](https://www.ans.org/news/article-7975/terrapower-begins-construction-on-natrium-power-plant-in-kemmerer/)) |
| Clean generation | Solar/wind using the interconnection (clean repowering) | Interconnection, land, ash landfills | Commercial | Xcel Sherco Solar 710 MW + synchronous condenser at a retired unit ([PV Tech](https://www.pv-tech.org/xcel-energy-retires-minnesota-coal-unit-eyes-710mw-solar-and-100-hour-battery-as-replacement)); LEAG 31 MWp PV on Jänschwalde ash landfill ([LEAG](https://www.leag.de/en/gigawattfactory/renewable-energies-1/)) |
| Clean generation | Synchronous condenser (generator decoupled from turbine, motor-driven, optionally with flywheel) | Generator, step-up transformer, interconnection | Commercial | ESB Moneypoint (Ireland): synchronous condenser with the world's largest flywheel, \~4,000 MWs inertia ([POWER](https://www.powermag.com/reinvention-award-finalist-moneypoint-synchronous-condenser/)) |
| Clean generation | Full biomass conversion (+ BECCS) | Boiler, mills (modified), turbine, rail/port | Commercial | Drax: four 660 MW units converted, first in 2013; BECCS pilots ([Drax](https://drax.com/?p=481); [IEA](https://www.iea.org/reports/ccus-around-the-world-in-2021/drax-beccs)); RWE's last two Dutch hard-coal plants converting to biomass ([RWE](https://www.rwe.com/en/our-portfolio/raw-materials-energy-sources/coal)) |
| Clean generation | Offshore-wind landing / converter station | Coastal site, interconnection | Commercial | Moneypoint: 1.4 GW floating wind plan ([OE Digital](https://www.oedigital.com/news/486818-green-atlantic-moneypoint-ireland-s-coal-fired-plant-site-to-become-green-energy-hub)); retired coastal coal plants in MA and NJ for offshore wind ([Baltimore Sun](https://www.pressreader.com/usa/baltimore-sun/20220720/281706913413395)) |
| Fuel & carbon | Ammonia co-firing (20% → 50%+) | Boiler, burners (new), turbine | Demonstration → commercial | JERA/IHI Hekinan Unit 4 (1 GW): 20% ammonia by heat at rated load in 2024; NOx no higher, SOx −20%, N2O below detection ([Ammonia Energy](https://ammoniaenergy.org/articles/jera-concludes-successful-co-firing-trial-at-hekinan)); NEDO targets 50%+ conversion demonstrations later this decade ([NEDO 2026](https://www.nedo.go.jp/content/800060305.pdf)) |
| Fuel & carbon | Post-combustion CCS (lifespan extension rather than repurposing) | Whole plant | Commercial (few units) | SaskPower Boundary Dam 3 (lignite): 721 kt captured in 2025, 7.3 Mt since 2014 ([SaskPower](https://www.saskpower.com/about-us/our-company/blog/2026/bd3-status-update-q4-2025)); Petra Nova at W.A. Parish restarted Sept 2023 ([Power Eng.](https://www.power-eng.com/emissions/groundbreaking-petra-nova-ccs-project-back-up-and-running-owner-says/)); Project Tundra (Milton R. Young, lignite), FID targeted 2027 ([Minnkota, Aug 2026](https://news.minnkota.com/post/project-tundra-announces-updated-development-structure-and-expanded-economic-opportunities)) |
| Fuel & carbon | Coal-to-gas conversion or replacement (a bridge, not decarbonisation) | Boiler/turbine (conversion) or site/interconnection (replacement) | Commercial | >100 U.S. conversions/replacements 2011–2019 ([POWER](https://www.powermag.com/retired-and-retiring-coal-plants-offer-the-grids-fastest-path-to-new-capacity/)); Vistra Coleto Creek repower (\~600 MW) ([Vistra](https://investor.vistracorp.com/2024-05-30-Vistra-Announces-Plans-to-Add-Up-to-2,000-MW-of-Gas-Fueled-Dispatchable-Power-in-ERCOT)); Homer City 4.5 GW gas + data-center campus ([Utility Dive](https://www.utilitydive.com/news/homer-city-gas-fired-power-station-data-center-firstenergy/744332/)) |

### 4.2 What differs by coal rank

- **BITST (bituminous).** Highest heating value and smallest furnaces per MW, so ammonia and biomass co-firing need fewer boiler changes; Japan, Korea, the UK and Ireland mostly burn imported bituminous coal, which is why ammonia co-firing (JERA) and biomass conversion (Drax) cluster here. U.S. bituminous units sit in PJM and the Southeast, where interconnection scarcity and data-center demand make site value high (Homer City, Talen in Maryland, [Canary Media](https://www.canarymedia.com/articles/energy-storage/coal-to-battery-maryland-first)).
- **SUBST (subbituminous, PRB).** Concentrated in the West and upper Midwest, near strong wind and solar resources. That makes interconnection reuse for renewables + storage the leading path (Sherco, Comanche), and Wyoming/Utah coal sites anchor the first coal-to-nuclear and hydrogen projects (Kemmerer, Intermountain). Low sulfur PRB coal means many units lack scrubbers, which lowers both retrofit cost and residual site value.
- **LIGST (lignite).** Units are large, mine-mouth and far from load; fuel cannot be economically transported, so a unit's economic life is tied to its mine. Repurposing therefore extends to the *mine*: PV and wind on reclaimed land, floating PV on pit lakes, giga-scale BESS (LEAG Jänschwalde 1 GW/4 GWh, Boxberg 400 MW plus a hydrogen hub; [LEAG](https://www.leag.de/en/gigawattfactory/batteriespeicher/gigabatteries/)), and pit-lake rehabilitation (AGL Loy Yang; [AGL](https://www.agl.com.au/about-agl/operations/agl-in-the-latrobe-valley/loy-yang-mine-rehabilitation)). Germany's lignite thermal-storage studies (StoreToPower; DLR Jänschwalde 500 MW reference unit) and Australia's Latrobe Valley batteries (Hazelwood, Yallourn replacement) are the main case base. Lignite also hosts the longest-running CCS units (Boundary Dam, Tundra) because owners see CCS as the only way to keep the mine.

### 4.3 Technical notes from the literature

- Thermal-storage repowering is most attractive where the steam turbine is relatively young and the unit is subcritical (≈540 °C steam), because nitrate molten salt caps at about 565 °C; supercritical units need higher-temperature media (sand, rock, ceramics) or accept derating.
- Round-trip efficiency for resistive-heater TES with a steam cycle is typically 35–45%; heat-pump-based Carnot batteries reach 50–60% but cost more. Economics depend on very low storage-capacity cost (tens of $/kWh) and on avoided interconnection and power-block capex.
- Malta's Duke study found that for older units, reusing only the site and interconnection for a standalone PHES plant was the most economic option, while steam-cycle reuse paid off for younger units ([APPA](https://www.publicpower.org/periodical/article/former-coal-plant-sites-get-second-life-with-energy-storage-systems)).

## 5. Gas-fired steam boilers: NGST

NGST units are the oldest and least efficient gas class (heat rates typically 10,000–12,000 Btu/kWh) and are already past their typical retirement age, so they are the first gas class to repurpose. Their pathways mirror coal ST (same Rankine power block), but with three differences: no ash ponds or coal yard, mostly urban or coastal sites with very high interconnection value, and a clean-burning boiler that can be converted to hydrogen more easily than a coal furnace.

### 5.1 Pathways for NGST

| Family | Pathway | What is reused | Maturity | Key evidence |
| --- | --- | --- | --- | --- |
| Storage | Standalone 4-h BESS on the site of retired steam units | Interconnection, land, local capacity value | Commercial | AES Alamitos (Long Beach, CA) 100 MW/400 MWh BESS replaced once-through-cooled 1950s steam units, first standalone BESS procured to replace a gas peaker ([AES](https://www.aes.com/eei-award)); Vistra Moss Landing BESS (up to 1.5 GW/6 GWh planned) beside retired 1950s steam units ([S&P](https://www.spglobal.com/market-intelligence/en/news-insights/articles/2023/5/outlook-2023-caiso-calling-all-resources-to-navigate-reliability-risks-74920837)); LS Power Ravenswood 316 MW BESS, NYC ([Utility Dive](https://www.utilitydive.com/news/replace-nyc-peakers-with-renewablesstorage-plant-owners-say-theyre-worki/577742/)); Eversource plans for the retired Mystic site ([Columbia SIPA 2025](https://www.sipa.columbia.edu/sites/default/files/2025-07/For_Publication_Roland_Berger_Stoupnitzky_2025.pdf)) |
| Storage | Thermal storage repowering of the steam turbine (as for coal) | Steam turbine-generator, condenser | Concept | Same technology base as Section 4; old NGST turbines (≈540 °C/165 bar subcritical) match nitrate-salt temperatures well; no dedicated NGST pilot found |
| Clean generation | Heat-recovery ("hot windbox") repowering: boiler replaced by GT + HRSG feeding the existing steam turbine | Steam turbine, condenser, cooling, switchyard | Commercial (since 1990s) | FPL Fort Myers and Sanford repowerings, NB Power Bayside ([Power Engineering](https://www.power-eng.com/operations-maintenance/repowering-and-retrofits-building-on-past-value/)); EIA notes old steam turbines reused in new CC units ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=4290)). Decarbonises only if the new GT later burns H2. |
| Clean generation | Synchronous condenser conversion | Generator, transformer | Commercial | Hawaiian Electric Kahului (Maui) units converted to non-generating synchronous condensers with start-up motors ([HECO](https://www.hawaiianelectric.com/hawaiian-electrics-renewable-energy-upgrades-on-maui-approved)); generic conversion engineering ([Power Engineering](https://www.power-eng.com/coal/converting-existing-synchronous-generators-into-synchronous-condensers/)) |
| Clean generation | Offshore-wind or transmission landing | Urban/coastal interconnection, oil tank yards | Commercial | Eastern Generation sold Astoria's No. 6 oil tank yard to a transmission developer delivering >1,200 MW of renewables to NYC, plus 135 MW Luyster Creek BESS ([S&P](https://www.spglobal.com/energy/en/news-research/latest-news/natural-gas/121721-eastern-generation-shutting-oil-fired-power-in-new-york-city-adding-battery-storage)) |
| Fuel & carbon | Hydrogen firing in the existing boiler | Boiler (new burners, BMS, FGR for NOx), turbine | Demonstration for utility scale; commercial for industrial boilers | B&W reports >60 industrial water-tube boilers firing H2 or blends, up to 100% ([B&W](https://www.babcock.com/home/products-services/environmental-solutions/environmental/decarbonization/hydrogen-combustion)); EPRI CFD study of 35/50/100% H2 in a tangential furnace ([EPRI](https://restservice.epri.com/publicdownload/000000003002028450/0/Product)) and boiler/HRSG fuel-conversion guide ([EPRI](https://restservice.epri.com/publicdownload/000000003002023231/0/Product)). Main issues: NOx from higher flame temperature, heat-transfer shift from radiant to convective sections. |
| Fuel & carbon | Biomethane/RNG substitution | Entire unit, unchanged | Commercial (fuel-limited) | Drop-in; limited by RNG supply and price, so rarely the main pathway for large NGST |

### 5.2 Notes on lifespan

- Most NGST capacity was built 1950s–1970s; the remaining fleet is about 45 years old on a capacity-weighted basis ([POWER](https://www.powermag.com/americas-aging-generation-fleet/)). Economic retirement is typically triggered by water rules (California's once-through-cooling policy forced the Alamitos, Huntington Beach, Redondo and Ormond Beach decisions; [SWRCB](https://www.waterboards.ca.gov/water_issues/programs/ocean/cwa316/saccwis/docs/2024/saccwis_report.pdf)) or NOx rules (New York's 2019 peaker rule, which retired about 650 MW; [S&P](https://www.spglobal.com/platts/en/market-insights/latest-news/natural-gas/040720-nearly-650-mw-of-new-york-city-peaking-capacity-will-retire-to-comply-with-tighter-regulations)).
- Reliability-must-run extensions are common: California extended several OTC units to end-2026 for reliability, showing that economic and policy lifespans can diverge from technical condition in both directions.
- Because these sites are in load pockets, interconnection reuse value is the highest of any class; the PEAK Coalition/Strategen study argues NYC's \~6 GW of peakers and old steam units could be retired by 2030 with storage, rooftop solar, offshore wind and efficiency ([Energy-Storage.news](https://www.energy-storage.news/news/new-york-citys-most-polluting-fossil-fuel-plants-can-retire-by-2030-thanks)).

## 6. Combined cycle: NGCT (gas-turbine side) and NGCA (steam side)

Combined-cycle plants are mostly mid-life (the U.S. fleet was largely built after 1999), so the literature treats them less as retirement candidates and more as assets to *decarbonise in place*: the gas turbine (NGCT) via hydrogen or CCS, the steam side (NGCA) via thermal storage or as a stand-alone generator for synchronous condensing. EIA splits the two because they age, retire and repurpose differently.

### 6.1 Pathways by component

| Component | Family | Pathway | Maturity | Key evidence |
| --- | --- | --- | --- | --- |
| NGCT | Fuel & carbon | Hydrogen blending in existing advanced-class GTs (new combustor/nozzle hardware for higher blends) | Demonstration (up to 50% vol) | Georgia Power / Mitsubishi M501GAC at Plant McDonough-Atkinson: 20% (2022) then 50% vol at part and full load (2025), \~22% CO2 cut ([GPB](https://www.gpb.org/news/2025/06/16/georgia-power-completes-test-of-hydrogen-fuel)); note that 50% by volume is only \~22% by energy |
| NGCT | Fuel & carbon | New H2-capable CC on the old site, fed by on-site electrolysis and cavern storage | Commissioning | IPP Renewed: two M501JAC, 30% H2 at start, target 100% ([Turbomachinery, 2026](https://www.turbomachinerymag.com/view/utah-hydrogen-project-links-storage-gas-turbines-and-transmission)) |
| NGCT + NGCA | Fuel & carbon | Post-combustion CCS (90–95% capture; \~20–40 kg CO2/MWh residual) | Early commercial | GCCSI briefing, May 2026 ([GCCSI](https://www.globalccsinstitute.com/wp-content/uploads/2026/08/GCCSI-Briefing-NGCC-w-CCS-20260501.pdf)); Net Zero Teesside Power 742 MW, FID Dec 2024 ([Equinor](https://www.equinor.com/news/20241210-approve-execution-of-uks-first-ccs-projects)); Calpine Sutter (550 MW, 2001 plant) DOE demo ([Power Engineering](https://www.power-eng.com/news/calpine-moves-forward-with-carbon-capture-demo-project-at-combined-cycle-plant-in-california/)); Calpine Baytown with \~2 Mt/yr storage by Exxon ([Carbon Herald](https://carbonherald.com/ccus-in-2025-an-end-of-year-review/)) |
| NGCA | Storage | Thermal storage feeding the HRSG or steam turbine (electric-heated rock, concrete, sand) so the bottoming cycle runs without the GT | Pilot | EPRI/Southern/Storworks 10 MWh concrete TES pilot at Plant Gaston ([Energy-Storage.news](https://www.energy-storage.news/testing-world-largest-10mwh-concrete-thermal-energy-storage-unit-complete/)); DOE crushed-rock TES (bGen) feasibility with an NGCC ([NETL](https://netl.doe.gov/sites/default/files/netl-file/21AES_Hack.pdf)); NGCC-SWITCC concept pairing TES with CCS to cover the solvent-regeneration steam load ([Limb et al., GHGT-16](https://www.engr.colostate.edu/~drherber/files/Limb2022b.pdf)) |
| NGCA | Clean generation | Steam turbine-generator converted to synchronous condenser (turbine removed, flywheel added) | Commercial | Uniper Killingholme (UK): two retired ST generators converted with flywheels for NESO's Stability Pathfinder after the plant moved from CC to open cycle ([Siemens Energy](https://www.siemens-energy.com/global/en/home/stories/killingholme-rotating-grid-stabilizer-conversion.html)) |
| NGCT | Clean generation | GT generator operated as synchronous condenser via SSS clutch | Commercial | Immingham B 299 MW OCGT with clutch for dual peaking/condensing duty, 2026 ([SSS Clutch](https://www.sssclutch.com/en/case-studies/immingham-b/)) |
| Whole plant | Storage | Co-located BESS using surplus interconnection while the CC keeps running | Commercial | Vistra Moss Landing BESS next to the 1,020 MW CC; AES Alamitos BESS beside its new CC (Section 5) |

### 6.2 Lifespan notes

- **Technical driver:** ageing costs for CC track equivalent operating hours and starts, not calendar years ([EIA/Sargent & Lundy](https://www.eia.gov/analysis/studies/powerplants/generationcost/pdf/full_report.pdf)); hot-gas-path parts are replaced on a schedule, so a CC can be life-extended almost indefinitely if revenues allow.
- **Economic driver:** capacity factors of efficient CCs rose in the 2010s with cheap gas and H/J-class efficiency gains ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=60984)), but older F-class and 1990s E-class units are being pushed into cycling duty as renewables grow, which accelerates wear and erodes margins. This makes the NGCT/NGCA split useful: an old CC may retire its steam side first (as at Killingholme) and keep the GT as a peaker.
- **Carbon policy:** EPA's 2024 carbon standards (which set CCS-based limits for existing coal and new baseload gas turbines, but deferred existing gas units) were proposed for repeal in 2025; the U.S. economic case for CCS now rests mainly on 45Q, while the UK uses CfD-style dispatchable power agreements.

## 7. Simple-cycle gas turbines: NGGT

For peakers, the literature converges on two routes: replace the energy service with batteries on the same interconnection, or keep the turbine and decarbonise its fuel. There is no steam cycle to reuse, so thermal-storage repowering does not apply; what survives is a fast-start interconnection in a load pocket, a synchronous generator, a gas lateral and a small, often urban, site.

### 7.1 Pathways for NGGT

| Family | Pathway | What is reused | Maturity | Key evidence |
| --- | --- | --- | --- | --- |
| Storage | Full replacement by 4–8 h BESS on the peaker site | Interconnection, land, local-capacity contract | Commercial | PSE Healthy Energy screened >1,000 U.S. gas/oil peakers across nine states for storage replacement ([PSE](https://www.psehealthyenergy.org/work/energy-storage-peaker-plant-replacement-project/)); CESA/Strategen Maine case: up to 200 MW of 4-h BESS cheaper over life than a new gas peaker ([Utility Dive](https://www.utilitydive.com/news/4-hour-batteries-best-replacements-for-aging-maine-peaker-plants-study/715118/)); NYPA RFP to put bulk BESS on its six NYC peaker sites ([NYPA](https://www.nypa.gov/news/press-releases/2022/20220421-battery)); PNNL equity analysis for Washington peakers ([OSTI](https://www.osti.gov/biblio/1922432)) |
| Storage | Hybrid: BESS integrated into GT controls, GT kept as backup (spinning reserve without fuel burn) | GT, controls, interconnection | Commercial | GE/SCE LM6000 Hybrid EGT: 10 MW/4.3 MWh battery + 50 MW GT at Norwalk and Rancho Cucamonga, \~50% fewer starts ([POWER](https://www.powermag.com/sce-ge-debut-battery-gas-turbine-hybrid-system-2/); [Renewable Energy World](https://www.renewableenergyworld.com/?p=8079830577)); Stanton Energy Reliability Center 98 MW hybrid ([GE](https://www.ge.com/news/press-releases/ge-renewable-energy-stanton-energy-reliability-center-implement-hybrid-electric-gas)) |
| Clean generation | Synchronous-condenser mode via SSS clutch | Generator, transformer | Commercial | Immingham B 299 MW OCGT (UK) built for dual peaking/condensing ([SSS Clutch](https://www.sssclutch.com/en/case-studies/immingham-b/)); retrofit clutches are offered for existing frame GTs |
| Fuel & carbon | Hydrogen retrofit of aeroderivatives | GT core, package, site | Demonstration → early commercial | NYPA Brentwood LM6000: 5–44% H2 blends in a commercial unit ([POWER](https://www.powermag.com/nypa-ge-successfully-pilot-hydrogen-retrofit-at-aeroderivative-gas-turbine/)); GE Vernova validated LM2500XPRESS DLE at 50% and LM6000VELOX SAC at 100% H2 (Nov 2026; [GE Vernova](https://www.gevernova.com/news/press-releases/ge-vernova-advances-hydrogen-capabilities-aeroderivative-gas-turbines-new-milestones)); RTX FT4000 dual-fuel nozzle tested at 100% H2 in rig ([OSTI](https://www.osti.gov/biblio/2397214)); EU HyPowerGT retrofit DLE combustor up to 100% H2 ([CORDIS](https://cordis.europa.eu/project/id/101136656/reporting/fr)) |
| Fuel & carbon | Hydrogen retrofit of heavy-duty frame GTs (7F class) | GT casing, rotor; new combustor | R&D (setback) | DOE-funded GE 7F mixed-mode H2 retrofit combustor terminated by DOE in Oct 2025 ([OSTI final report](https://www.osti.gov/servlets/purl/3018361)) — a reminder that federal support for H2 retrofits has shrunk |
| Fuel & carbon | Ammonia-fired GT | New combustor on F-class frames | Demonstration | IHI/GE Vernova 100% ammonia at full-load F-class combustor conditions (March 2026), commercial target 2030 for 6F.03, 7F, 9F ([GE Vernova](https://www.gevernova.com/news/press-releases/ihi-ge-vernova-achieve-milestone-100-ammonia)); IHI small liquid-ammonia GT targeted for commercial use in FY2026 ([NEDO GI Fund](https://green-innovation.nedo.go.jp/en/article/ammonia/)) |
| Fuel & carbon | Renewable liquid fuels (biodiesel, renewable diesel) in dual-fuel GTs | Entire unit | Commercial | Hawaiian Electric's new Waiau aeroderivatives start on biodiesel ([Power Engineering](https://www.power-eng.com/gas/turbines/hawaiian-electric-to-repower-waiau-plant-with-biodiesel-burning-turbines/)); see Section 9 |

### 7.2 Lifespan notes

- Peakers run at low capacity factors (often <10%), so calendar age matters less than starts; a 1970s frame unit may be technically sound yet economically obsolete because of heat rate (>12,000 Btu/kWh) and NOx.
- Air rules, not wear, set most retirement dates: New York's 2019 peaker NOx rule retired \~650 MW and forced retrofits on \~1,300 MW ([S&P](https://www.spglobal.com/platts/en/market-insights/latest-news/natural-gas/040720-nearly-650-mw-of-new-york-city-peaking-capacity-will-retire-to-comply-with-tighter-regulations)).
- Capacity accreditation decides which replacement wins: under ISO-NE's current rules 2-h BESS was cheapest, while ELCC accreditation favoured 4-h BESS (CESA). Lifespan models for NGGT should therefore include the accreditation regime as a driver.
- Many of these units are aeroderivatives that can be sold and relocated; resale value is a real, under-studied end-of-life option.

## 8. Gas reciprocating engines: NGIC

NGIC plants are modular (typically 4–20 MW per engine), young, efficient at part load and fuel-flexible, so the literature frames them as *conversion* candidates (new fuels, hybridisation) rather than *repurposing* candidates. Their physical assets are the least site-bound of any class: engines can be overhauled, re-fuelled or moved.

### 8.1 Pathways for NGIC

| Family | Pathway | What is reused | Maturity | Key evidence |
| --- | --- | --- | --- | --- |
| Fuel & carbon | Hydrogen blending in existing engines (unmodified up to \~25% vol) | Engine, plant | Demonstration | Wärtsilä 50SG at WEC Energy's 55 MW A.J. Mihm plant (MI): 25% vol H2 at 95% load, 17% at full load, NOx compliant, EPRI-validated ([Wärtsilä](https://www.wartsila.com/media/news/23-03-2023-commercially-operated-wartsila-engine-runs-on-25-vol-hydrogen-blend-a-world-first-3245232)) |
| Fuel & carbon | 100% hydrogen engines (new build or major conversion) | Site, interconnection, balance of plant | Demonstration (2026) | Wärtsilä 31H2 ran on 100% H2 supplying Spain's grid at Bermeo, June 2026 ([Wärtsilä](https://www.wartsila.com/jpn/en/media/news/11-06-2026-world-s-first-large-scale-100-hydrogen-engine-tested-at-wartsila-s-bermeo-laboratory-to-support-the-spanish-grid-3760292)); 100% H2-ready plant concept certified by TÜV SÜD ([Power Engineering](https://www.power-eng.com/hydrogen/wartsila-announces-100-hydrogen-ready-engine-power-plant/)) |
| Fuel & carbon | Biogas / landfill gas / RNG | Engine (gas train, controls) | Commercial | Engines are the standard prime mover for biogas power; Caterpillar notes RNG's RIN/LCFS credits now often make pipeline injection more valuable than on-site power ([Cat](https://www.cat.com/en_US/by-industry/electric-power/Articles/White-papers/harnessing-the-power-of-biogas.html)) |
| Fuel & carbon | E-methane / synthetic methane | Entire unit, unchanged | Concept | Drop-in fuel; cost of e-methane is the barrier (Section 10) |
| Storage | Engine + BESS hybrid; engines move to backup duty | Engine, interconnection | Commercial | Engines' fast start and high part-load efficiency complement storage in renewables-heavy systems ([POWER](https://www.yahoo.com/news/reciprocating-engine-technology-supports-grid-122148152.html)) |
| Clean generation | Replacement by solar + storage on the site | Interconnection, land | Commercial | Same logic as NGGT; most relevant for older, smaller municipal engine plants |

### 8.2 Lifespan notes

- Technical life is governed by running hours and overhaul intervals (major overhauls every \~60,000–90,000 h for large medium-speed engines), so an engine plant can be life-extended in modular steps.
- Utility-scale NGIC capacity grew mainly after 2010 (Wärtsilä, Jenbacher, Caterpillar), so few units are near retirement; the policy question is whether new NGIC plants built today are designed hydrogen-ready to avoid stranded-asset risk.
- New demand from data centres and behind-the-meter loads is extending the economic life of the engine class rather than shortening it.

## 9. Distillate-oil units: DFOST, DFOGT, DFOIC

Distillate units are defined less by their prime mover than by their *role*: winter fuel-security backup in gas-constrained regions, and primary supply on islands and remote grids. Their most distinctive repurposing pathway is a drop-in fuel switch to renewable liquid fuels, because liquid-fuel storage (on-site tanks) is itself the reliability service.

### 9.1 Context

- About 70% of U.S. petroleum-fired capacity predates 1980; oil steam units run at \~10% capacity factor ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=31232)).
- New England holds \~20% of U.S. petroleum capacity; \~2.3 GW are mainly-DFO combustion turbines, and \~41% of its gas capacity can switch to DFO. In the January 2026 winter storm, oil topped the ISO-NE fuel mix (\~8 GW) ([EIA, Jan 2026](https://www.eia.gov/todayinenergy/detail.php?id=67104)). Any repurposing of DFOGT/DFOIC in cold regions must replace this multi-day, fuel-secure capacity, not just energy.
- Caveat for the taxonomy: most large U.S. oil-fired *steam* units burn residual fuel oil (RFO), not DFO (e.g. Hawaii's LSFO units). DFOST is therefore a small class; RFOST should be checked as a possible separate category.

### 9.2 Pathways by prime mover

| PM | Family | Pathway | Maturity | Key evidence |
| --- | --- | --- | --- | --- |
| DFOST | Clean generation | Replace boilers with fast-start biodiesel/renewable-fuel-capable CTs on the same site | Under construction | Hawaiian Electric Waiau: six oil steam units (58–76 years old) replaced by \~42 MW aeroderivatives starting on biodiesel, later renewable gas or H2 ([HECO](https://www.hawaiianelectric.com/hawaiian-electrics-waiau-repower-project-selected); [Turbomachinery, 2026](https://www.turbomachinerymag.com/view/hawaiian-electric-orders-six-ge-vernova-lm6000velox-units-to-repower-waiau-plant)) |
| DFOST | Clean generation | Synchronous condenser conversion of oil steam generators | Commercial | HECO Kahului (Maui) units converted with start-up motors ([HECO](https://www.hawaiianelectric.com/hawaiian-electrics-renewable-energy-upgrades-on-maui-approved)) |
| DFOST | Storage | BESS replacing retired oil/coal steam on the site | Commercial | Plus Power Kapolei 185 MW/565 MWh enabled AES Hawaii coal retirement ([ASCE](https://asce.org/publications-and-news/civil-engineering-source/civil-engineering-magazine/article/2024/03/large-battery-energy-storage-system-now-operating-in-hawaii)); HNEI studies quantify how much oil steam on Oʻahu can retire with solar + storage ([HNEI](https://www.hnei.hawaii.edu/wp-content/uploads/Oahu-Retirement-Study.pdf)) |
| DFOGT | Fuel & carbon | Renewable diesel (HVO), biodiesel or renewable naphtha as drop-in fuel | Commercial (fuel-limited) | Uniper ran the first GT trial on HVO in 2021, with later trials in Germany and the UK ([ETN IGTC 2025](https://www.e3s-conferences.org/articles/e3sconf/pdf/2025/63/e3sconf_igtc2025_01007.pdf)); Hamakua Energy (Hawaiʻi Island, 60 MW CC) burns 25–33% biodiesel and plans 100% renewable fuels from 2031 ([Hawaii Tribune-Herald](https://hawaiitribune-herald.com/2024/09/06/hawaii-news/hamakua-energy-plans-to-convert-power-plant-to-100-renewable-fuels/amp/)) |
| DFOGT | Storage | Peaker units demolished, BESS built on the site and interconnection | Commercial | Puerto Rico: Genera PR/Tesla 430 MW of BESS at six legacy plants (Cambalache, Vega Baja, Palo Seco, Yabucoa, Aguirre, Costa Sur); Vega Baja peakers demolished for 49 MW BESS; Yabucoa Frame 5 units retired for 40 MW BESS ([PRFAA, Jan 2026](https://www.prfaa.pr.gov/recent-press-releases/governor-gonzalez-colon-administration-advances-initiatives-to-reduce-load-shedding-and-increase-energy-reserves); [San Juan Daily Star](https://www.sanjuandailystar.com/post/genera-pr-submits-plan-to-decommission-yabucoa-peaker-units)) |
| DFOGT | Clean generation | Hybrid with BESS; synchronous-condenser mode via clutch | Commercial | Same technologies as NGGT (Section 7) |
| DFOIC | Storage + clean generation | Solar/wind + BESS hybrid microgrids with "diesel-off" operation; engines kept as backup | Commercial | Kodiak (AK) went from \~60% hydro/40% diesel to >99% hydro + wind with batteries and flywheels ([Renewable Energy World](https://www.renewableenergyworld.com/?p=208635)); Shungnak (AK) 225 kW PV + battery with diesel-off ([REW](https://www.renewableenergyworld.com/solar/microgrid-offsets-diesel-to-power-a-rural-alaskan-village/)); NREL remote-microgrid guidance ([NREL](https://nrel.gov/docs/fy25osti/90685.pdf)) |
| DFOIC | Fuel & carbon | Renewable diesel/biodiesel in dual-fuel engines; future e-fuels, ammonia or methanol engines | Commercial (bio) / demo (e-fuels) | Schofield Generating Station (Oʻahu): six Wärtsilä dual-fuel engines permitted for biodiesel and ULSD ([Power Engineering](https://www.power-eng.com/onsite-power/schofield-generating-station-highlights-value-of-reciprocating-engines/)) |

### 9.3 Lifespan notes

- Technical lifespans are long because annual hours are tiny, so these units are typically retired by emissions rules, capacity-market rule changes, or island IRPs rather than wear.
- On islands, the binding constraint is system strength and inertia, so retiring oil steam units usually requires synchronous condensers or grid-forming inverters in parallel with BESS (Hawaiʻi, Puerto Rico).
- Renewable liquid fuels face feedstock limits and competition from aviation (SAF), so the literature treats them as a low-volume backup fuel rather than a bulk energy source (Hawaiʻi State Energy Office [Alternative Fuels Study](https://energy.hawaii.gov/wp-content/uploads/2025/01/HSEO-Alternative-Fuels-Study-Final-Report.pdf)).

## 10. Fuel and carbon conversion pathways across classes

Fuel and carbon conversion projects reuse fossil sites mainly for their grid connection, water rights, industrial zoning and port or rail access, not their prime movers. That makes them largely PM-agnostic, but they cluster at large coal and lignite sites (ST classes) because those sites are biggest and best connected. EPRI frames this as using a retired coal site to anchor a net-zero industrial cluster ([EPRI 2023](https://restservice.epri.com/publicdownload/000000003002026481/0/Product)).

| Pathway | What the old plant contributes | Maturity | Examples on former or operating power-plant sites |
| --- | --- | --- | --- |
| Electrolytic hydrogen hub (+ storage) | Grid connection, water, land, sometimes district-heat link and salt geology | Commissioning / under construction | ACES Delta at Intermountain (UT), 220 MW, two salt caverns (Section 4); Vattenfall Moorburg (Hamburg, hard coal, retired 2021 after six years) planned as a 100 MW electrolysis hub ([Argus](https://www.argusmedia.com/en/news/2164807-rwe-steag-uniper-vattenfall-win-coal-closure-deals)); LEAG H2UB Boxberg (lignite) ([Valve World](https://www.valveworldexpo.com/en/Media_News/News/Business_News_Archive/Hydrogen_and_electricity_storage_centre_at_former_lignite_site)); ESB Moneypoint long-term H2 plan |
| Ammonia as fuel and storage vector | Coal boiler (co-firing), port and tank farms | Demonstration → early commercial | JERA Hekinan 20% → 50%+ (Section 4); IHI/GE 100% NH3 F-class combustor (Section 7) |
| E-methanol / e-fuels (H2 + captured CO2) | Port, grid, water, CO2 from on-site or nearby sources | Pilot → FID stage | STEAG Lünen coal plant supplied CO2 to a CRI/MHPS methanol pilot (MefCO2) ([renewable-carbon.eu](https://renewable-carbon.eu/news/coal-power-plant-providing-carbon-dioxide-for-methanol-production/)); ABEL Energy Bell Bay Powerfuels on the site of the former Bell Bay power station (Tasmania), \~300 kt/yr methanol target \~2028 ([CSIRO HyResource](https://research.csiro.au/hyresource/abel-energy-bell-bay-powerfuels-project)); DAC-2-eMethanol on a former coal site in North Rhine-Westphalia ([EFRE.NRW](https://www.efre.nrw/en/dac-2-emethanol-liquidsolartm)); CRI George Olah plant, Iceland, 4,000 t/yr methanol from geothermal-plant CO2 ([IEEE Spectrum](https://spectrum.ieee.org/methanolfueled-cars-could-drive-us-toward-an-emissionless-future)) |
| Biomass conversion + BECCS (negative emissions) | Boiler, turbine, rail/port | Commercial (biomass); pre-FID (BECCS) | Drax (Section 4) |
| Direct air capture (DAC) hubs | Interconnection, land, CO2 storage geology | Stalled | CarbonCapture paused Project Bison (WY) because it could not secure enough carbon-free power ([E&E News](https://www.eenews.net/articles/project-bison-fails-whats-next-for-the-carbon-removal-megaproject)); WRI notes DAC on a fossil-heavy grid erodes net removals ([WRI](https://www.wri.org/technical-perspectives/scaling-direct-air-capture-states)). Lesson: DAC at a fossil site works only if paired with the site's new clean generation or nuclear heat. |
| Critical-mineral recovery from coal ash (coal classes only) | Ash ponds and landfills already being closed under CCR rules | Pilot | Southern Company: \~200 Mt of ash in its ponds, >500 ppm total REE at many sites, REE extraction being added upstream of ash beneficiation ([NETL/Southern](https://netl.doe.gov/sites/default/files/netl-file/Yeboah_CBW24.pdf)); NETL TREE pilot plant near Gillette, WY (PRB subbituminous ash) ([NETL](https://netl.doe.gov/node/14665)); UT Austin estimates up to \~11 Mt of REE in U.S. coal ash ([BEG/UT](https://www.beg.utexas.edu/files/content/beg/ext-aff/2025/07/Coal%20Ash%20Holds%20Unexpected%20Wealth%20in%20Rare%20Earth%20Elements.pdf)) |
| Data centres and large loads (site reuse, not decarbonisation per se) | Interconnection, water, land | Commercial | Homer City (PA) gas-powered campus; Ding et al. (MIT) TES + zero-carbon data centres on coal sites (Section 4) |

Two cross-cutting findings stand out. First, almost every fuel-conversion pathway is limited by the clean electricity or biomass supply, not by the plant hardware; the hardware is usually the cheap part. Second, U.S. federal support (DOE OCED demonstrations, hydrogen hubs, IRA credits) was cut back substantially in 2025, so the pipeline of U.S. fuel-conversion projects in this table is now more uncertain than the European and Japanese ones.

## 11. Research gaps and implications for lifespan modelling

The literature is rich on coal-site reuse and peaker replacement but thin on gas steam, combined-cycle steam sides and oil units, and almost none of it links repurposing options back to lifespan. That link is the clearest contribution a Fuel + PM framework can make.

### 11.1 Gaps found

1. **No unit-level dataset of repurposing outcomes.** Cases are scattered across news, IRPs and company releases; no one has coded EIA-860 retired units by what replaced them (BESS, gas, nuclear, nothing). Building this from EIA-860 retirements + interconnection-queue "replacement" requests (PJM RGIS, SIS filings) would be novel.
2. **Thermal-storage repowering lacks commercial evidence outside China.** Western work is feasibility studies (Malta/Duke, StoreToPower, EPRI) and 10 MWh pilots; Chinese projects retrofit *operating* units. Performance and cost data from Suzhou (1,000 MWh) and Bajiao are the best near-term evidence.
3. **NGST and DFOST are under-studied** despite being the oldest classes, with the highest-value urban sites.
4. **CC steam-side (NGCA) repurposing** appears only in UK stability-pathfinder cases and TES patents; no peer-reviewed techno-economic study was found.
5. **Coal-rank effects** on repurposing (furnace size for co-firing, ash chemistry for REE, mine coupling for lignite) are noted in engineering reports but not modelled systematically.
6. **Policy volatility** (2025 cuts to U.S. DOE demonstrations, hydrogen hubs, IRA credits; proposed repeal of EPA carbon standards) makes U.S. economic-lifespan projections far less stable than technical ones.

### 11.2 Suggested modelling structure

- **Technical lifespan** per Fuel + PM, driven by the ageing metric that matters: calendar years and boiler creep for ST classes; equivalent operating hours for NGCT/NGCA; starts for NGGT/DFOGT; running hours and overhauls for NGIC/DFOIC.
- **Economic lifespan** as the point where going-forward cost exceeds revenue, with explicit drivers by class: environmental retrofit capex (coal), water rules (NGST), NOx and capacity accreditation (peakers), and fuel-security payments (DFO in New England).
- **Repurposing option value** added to the retirement decision: interconnection value (MW × regional queue delay), reusable-equipment value (ST only), and site value (land, water, port). Units with high option value may retire *earlier* than their technical life, because the site is worth more repurposed.
- **Pathway eligibility rules** by PM, taken from the matrix in Section 3 (e.g. thermal-storage repowering only for ST/CA; clutch condensing only for GT; drop-in liquid fuels only for DFO units).

## 12. Key references

The most useful starting sources, grouped by type. Every case in Sections 4–10 links to its own source inline.

**Peer-reviewed and academic literature**

- Ding, Mallapragada, Patel & Stoner (2024), *Repurposing Coal Power Plants into Thermal Energy Storage for Supporting Zero-carbon Data Centers* — [MIT Energy Initiative](https://energy.mit.edu/publication/repurposing-coal-power-plants-into-thermal-energy-storage-for-supporting-zero-carbon-data-centers/)
- *Are Carnot Batteries an Alternative When Repurposing Coal Power Plants in Europe?* (IRES 2022) — [Atlantis Press](https://atlantis-press.com/proceedings/ires-22/125987305)
- Jäger et al. (2026), *Framework conditions for multi-service Thermal Storage Power Plants*, Journal of Energy Storage — [DLR elib](https://elib.dlr.de/225473/1/2026_Journal%20of%20Energy%20Storage_Jaegeretal_TSPP-Framework%20conditions.pdf)
- Wongel et al. (2025), *Thermal Energy Storage in Dirt for Repowering Decommissioned Coal Plants*, Findings — [DOI 10.32866/001c.141340](https://iro.uiowa.edu/esploro/outputs/journalArticle/Thermal-Energy-Storage-in-Dirt-for/9985113004302771)
- Davis, Holladay & Sims (2022), *Coal-Fired Power Plant Retirements in the United States*, NBER EEPE — [UChicago Press](https://www.journals.uchicago.edu/doi/10.1086/717217)
- *The retirement cliff: Power plant lives and their policy implications* — [McMaster](https://experts.mcmaster.ca/scholarly-works/3562801)
- Yan et al. (2026), *Molten-Salt-Based Thermal Storage for Thermal Power Plant Peaking*, Energies — [DOAJ](https://doaj.org/article/48b0ea2f32634fc68cd0a1ac64873dfc)
- Limb et al. (2022), *NGCC-SWITCC: NGCC with integrated thermal storage and carbon capture*, GHGT-16 — [PDF](https://www.engr.colostate.edu/~drherber/files/Limb2022b.pdf)
- Cappellini, Castagna & Ravelli, *Hydrogen impact on gas turbine operating flexibility in simple and combined cycle mode*, Cleaner Energy Systems — [PDF](https://aisberg.unibg.it/retrieve/b065e147-0af0-4299-8e1c-8f4755f98fd4/CLES100229-final.pdf)

**Agency, lab and institute reports**

- INL/ANL/ORNL (2022), *Investigating Benefits and Challenges of Converting Retiring Coal Plants into Nuclear Plants* — [OSTI](https://www.osti.gov/biblio/1886660); DOE *Coal-to-Nuclear Transitions: An Information Guide* (2024) — [DOE](https://www.energy.gov/sites/default/files/2024-05/Coal-to-Nuclear%20Transitions%20An%20Information%20Guide.pdf)
- EPRI Coal Repowering white papers (2023): [bulk energy storage](https://restservice.epri.com/publicdownload/000000003002025590/0/Product), [gas and hydrogen](https://restservice.epri.com/publicdownload/000000003002025894/0/Product), [net-zero industrial clusters](https://restservice.epri.com/publicdownload/000000003002026481/0/Product), [screening tool](https://restservice.epri.com/publicdownload/000000003002027841/0/Product); EPRI H2 cofiring in a coal furnace ([PDF](https://restservice.epri.com/publicdownload/000000003002028450/0/Product)) and boiler/HRSG fuel conversion ([PDF](https://restservice.epri.com/publicdownload/000000003002023231/0/Product))
- Malta Inc. / DOE, *Repurposing Fossil-Fueled Assets for Energy Storage*, final report — [OSTI](https://www.osti.gov/servlets/purl/1874051)
- RMI, *Clean Repowering* — [RMI](https://rmi.org/insight/clean-repowering)
- EIA, *Generating Unit Annual Capital and Life Extension Costs Analysis* (Sargent & Lundy) — [EIA](https://www.eia.gov/analysis/studies/powerplants/generationcost/pdf/full_report.pdf); EIA Today in Energy on coal retirements ([2021](https://www.eia.gov/todayinenergy/detail.php?id=50658)), oil-fired capacity ([2017](https://www.eia.gov/todayinenergy/detail.php?id=31232)), New England oil in winter ([2026](https://www.eia.gov/todayinenergy/detail.php?id=67104))
- Global CCS Institute, *NGCC with CCS* briefing (May 2026) — [GCCSI](https://www.globalccsinstitute.com/wp-content/uploads/2026/08/GCCSI-Briefing-NGCC-w-CCS-20260501.pdf)
- PSE Healthy Energy, *Energy Storage Peaker Plant Replacement Project* — [PSE](https://www.psehealthyenergy.org/work/energy-storage-peaker-plant-replacement-project/); CESA/Strategen, *Battery Storage for Fossil-Fueled Peaker Plant Replacement: A Maine Case Study* (2024) — [CESA](https://www.cesa.org/wp-content/uploads/Battery-Storage-for-Fossil-Fueled-Peaker-Plant-Replacement-A-Maine-Case-Study.pdf); PNNL peaker equity analysis — [OSTI](https://www.osti.gov/biblio/1922432)
- Hawaiʻi State Energy Office, *Alternative Fuels Study* (2025) — [HSEO](https://energy.hawaii.gov/wp-content/uploads/2025/01/HSEO-Alternative-Fuels-Study-Final-Report.pdf); HNEI Oʻahu retirement studies — [HNEI](https://www.hnei.hawaii.edu/wp-content/uploads/Oahu-Retirement-Study.pdf)
- California SWRCB, once-through-cooling advisory committee report (2024) — [SWRCB](https://www.waterboards.ca.gov/water_issues/programs/ocean/cwa316/saccwis/docs/2024/saccwis_report.pdf)
- Columbia SIPA / Roland Berger (2025), retired-plant redevelopment cases incl. Mystic — [PDF](https://www.sipa.columbia.edu/sites/default/files/2025-07/For_Publication_Roland_Berger_Stoupnitzky_2025.pdf)

**Industry and news (selected)**

- POWER, *Retired and Retiring Coal Plants Offer the Grid's Fastest Path to New Capacity* (2025) — [POWER](https://www.powermag.com/retired-and-retiring-coal-plants-offer-the-grids-fastest-path-to-new-capacity/); *America's Aging Generation Fleet* — [POWER](https://www.powermag.com/americas-aging-generation-fleet/)
- APPA, *Former Coal Plant Sites Get Second Life With Energy Storage Systems* — [APPA](https://www.publicpower.org/periodical/article/former-coal-plant-sites-get-second-life-with-energy-storage-systems)
- PJM Inside Lines, FERC acceptance of Replacement Generation Interconnection Service — [PJM](https://insidelines.pjm.com/ferc-approves-streamlined-process-to-replace-retiring-facilities/)
- Global Energy Monitor wiki unit pages (e.g. [Yallourn](https://www.gem.wiki/Yallourn_W_power_station), [Coleto Creek](https://gem.wiki/Coleto_Creek_power_station)) for unit-level status and fuel

Note: fuel-rank assignments for individual plants in Sections 3–4 (e.g. which units burn subbituminous vs bituminous coal) are from general knowledge and should be verified against EIA-860 before use in modelling.
