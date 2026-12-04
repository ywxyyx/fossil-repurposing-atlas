"""Build the Fossil Repurposing Atlas dataset from EIA-860 / EIA-860M.

Usage:
    python scripts/build.py \
        --eia860m data/raw/december_generator2025.xlsx \
        --eia860  data/raw/3_1_Generator_Y2025.xlsx

Outputs
    data/processed/units.csv    one row per generator in the 11 Fuel + PM classes
    data/processed/plants.csv   one row per plant (status, dominant class, signals)
    docs/plants.json            compact plant records for the web map
    docs/cases.json             curated repurposing projects (from data/curated)
    docs/lifespans.json         class lifespans (from config/lifespans.csv)
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CLASSES = ['NGST', 'NGCA', 'NGCT', 'NGGT', 'NGIC', 'BITST', 'SUBST', 'LIGST', 'DFOST', 'DFOGT', 'DFOIC']
CLEAN_PM = {'BA': 'Battery storage', 'PV': 'Solar PV', 'WT': 'Wind', 'FW': 'Flywheel',
            'CE': 'Compressed air storage', 'ES': 'Energy storage', 'FC': 'Fuel cell'}
NEAR_KM = 1.5


def num(s):
    return pd.to_numeric(s, errors='coerce')


def clean(x):
    """JSON-safe scalar."""
    if x is None:
        return None
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, (float, np.floating)):
        return None if math.isnan(x) else float(x)
    return x


def load_860m(path):
    sheets = {}
    for name in ('Operating', 'Retired', 'Planned'):
        d = pd.read_excel(path, sheet_name=name, header=2)
        d = d[d['Plant ID'].notna()].copy()
        d['pid'] = num(d['Plant ID']).astype('Int64')
        d['es'] = d['Energy Source Code'].astype(str).str.strip()
        d['pm'] = d['Prime Mover Code'].astype(str).str.strip()
        d['cls'] = d['es'] + d['pm']
        d['mw'] = num(d['Nameplate Capacity (MW)']).fillna(0)
        d['lat'] = num(d['Latitude'])
        d['lon'] = num(d['Longitude'])
        sheets[name] = d
    o, r, p = sheets['Operating'], sheets['Retired'], sheets['Planned']
    o['oy'] = num(o['Operating Year']); o['ry'] = num(o['Planned Retirement Year'])
    r['oy'] = num(r['Operating Year']); r['ry'] = num(r['Retirement Year'])
    p['py'] = num(p['Planned Operation Year'])
    return o, r, p


def load_lifespans():
    d = pd.read_csv(ROOT / 'config/lifespans.csv')
    return {k: float(v) for k, v in zip(d.fuel_pm, d.lifespan_years) if pd.notna(v)}


def expected_retirement(row, life):
    """(year, basis) for a non-retired unit. basis: reported | lifespan | none."""
    if not pd.isna(row.ry):
        return int(row.ry), 'reported'
    L = life.get(row.cls)
    if L and not pd.isna(row.oy):
        return int(round(row.oy + L)), 'lifespan'
    return None, 'none'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--eia860m', required=True, help='EIA-860M monthly generator workbook')
    ap.add_argument('--eia860', help='EIA-860 annual 3_1_Generator workbook (CCS flag, planned conversions)')
    a = ap.parse_args()

    life = load_lifespans()
    o, r, p = load_860m(a.eia860m)

    # ---- units in the 11 classes
    uo = o[o.cls.isin(CLASSES)].copy(); uo['status'] = np.where(uo.ry.notna(), 'planned_retirement', 'operating')
    ur = r[r.cls.isin(CLASSES)].copy(); ur['status'] = 'retired'
    U = pd.concat([uo, ur], ignore_index=True)
    exp = U.apply(lambda x: expected_retirement(x, life) if x.status != 'retired' else (None, None), axis=1)
    U['expected_retirement_year'] = [e[0] for e in exp]
    U['expected_retirement_basis'] = [e[1] for e in exp]
    U['past_lifespan'] = (U.expected_retirement_basis == 'lifespan') & (U.expected_retirement_year <= 2025)
    units_out = U.rename(columns={'pid': 'eia_plant_id', 'Generator ID': 'generator_id', 'cls': 'fuel_pm',
                                  'mw': 'nameplate_mw', 'oy': 'operating_year', 'ry': 'retirement_year'})
    units_out = units_out[['eia_plant_id', 'Plant Name', 'Plant State', 'generator_id', 'fuel_pm', 'nameplate_mw',
                           'operating_year', 'status', 'retirement_year', 'expected_retirement_year',
                           'expected_retirement_basis', 'past_lifespan']]
    (ROOT / 'data/processed').mkdir(parents=True, exist_ok=True)
    units_out.to_csv(ROOT / 'data/processed/units.csv', index=False)

    # ---- plant info (coordinates from any sheet)
    info = pd.concat([o, r, p])[['pid', 'Plant Name', 'Plant State', 'Entity Name', 'Balancing Authority Code', 'lat', 'lon']]
    info = info.dropna(subset=['lat', 'lon']).drop_duplicates('pid').set_index('pid')

    # ---- optional annual 860 signals
    ccs, conv = set(), pd.DataFrame()
    if a.eia860:
        ann = pd.read_excel(a.eia860, sheet_name='Operable', header=1)
        ann['pid'] = num(ann['Plant Code']).astype('Int64')
        ccs = set(ann[ann['Carbon Capture Technology?'].astype(str).str.upper().eq('Y')].pid.dropna().astype(int))
        conv = ann[ann['Planned Energy Source 1'].notna() & (ann['Planned Energy Source 1'].astype(str).str.strip() != '')]

    # ---- clean-tech plants for proximity matching
    rows = []
    for d, lab, ycol in ((o, 'operating', 'oy'), (p, 'planned', 'py')):
        x = d.copy()
        x['t'] = x.pm.map(CLEAN_PM)
        x.loc[x.es == 'NUC', 't'] = 'Nuclear'
        x = x[x.t.notna()]
        g = x.groupby(['pid', 't']).agg(n=('Plant Name', 'first'), lat=('lat', 'first'), lon=('lon', 'first'),
                                         mw=('mw', 'sum'), yr=(ycol, 'min')).reset_index()
        g['st'] = lab
        rows.append(g)
    C = pd.concat(rows).dropna(subset=['lat', 'lon'])

    plants = []
    for pid, uu in U.groupby('pid'):
        pid = int(pid)
        if pid not in info.index:
            continue
        i = info.loc[pid]
        sig = []
        # same-plant clean tech and new units
        for _, v in C[C.pid == pid].iterrows():
            sig.append([v.t, v.st, round(float(v.mw), 1), clean(v.yr), None, None])
        for _, v in p[(p.pid == pid) & (p.cls.isin(CLASSES) | p.es.isin(['NG', 'H2', 'OBG', 'LFG']))].iterrows():
            sig.append([f'New fossil/other unit ({v.cls})', 'planned', round(float(v.mw), 1), clean(v.py), None, None])
        coal = uu[uu.cls.isin(['BITST', 'SUBST', 'LIGST']) & (uu.status == 'retired')]
        if len(coal):
            ng = uu[uu.cls.str.startswith('NG') & (uu.status != 'retired')]
            new = ng[ng.oy.fillna(0) >= coal.ry.min() - 1]
            if len(new):
                sig.append(['Gas units added after coal retirement', 'operating', round(float(new.mw.sum()), 1), clean(new.oy.min()), None, None])
            same = set(coal['Generator ID'].astype(str)) & set(ng[ng.cls == 'NGST']['Generator ID'].astype(str))
            if same:
                sig.append(['Coal unit(s) converted to gas', 'operating', None, None, None, None])
        if len(conv):
            for _, v in conv[conv.pid == pid].iterrows():
                sig.append([f"Planned conversion: {v['Energy Source 1']}{v['Prime Mover']} to {v['Planned Energy Source 1']}",
                            'planned', None, clean(num(pd.Series([v['Planned Repower Year']]))[0]), None, None])
        if pid in ccs:
            sig.append(['Carbon capture reported', 'operating', None, None, None, None])
        # proximity (separate EIA plant IDs)
        dy = (C.lat.values - i.lat) * 111
        dx = (C.lon.values - i.lon) * 111 * np.cos(np.radians(i.lat))
        dist = np.hypot(dx, dy)
        m = (dist <= NEAR_KM) & (C.pid.values != pid)
        for (_, v), km in zip(C[m].iterrows(), dist[m]):
            sig.append([v.t, v.st, round(float(v.mw), 1), clean(v.yr), str(v.n), round(float(km), 2)])

        mwc = uu.groupby('cls').mw.sum()
        st = set(uu.status)
        S = 'ret' if st == {'retired'} else ('part' if 'retired' in st else 'op')
        pr = uu.loc[uu.status == 'planned_retirement', 'ry']
        rr = uu.loc[uu.status == 'retired', 'ry']
        code = {'operating': 'op', 'planned_retirement': 'pr', 'retired': 'ret'}
        plants.append(dict(
            i=pid, n=str(i['Plant Name']), s=str(i['Plant State']), o=str(i['Entity Name']),
            ba=None if pd.isna(i['Balancing Authority Code']) else str(i['Balancing Authority Code']),
            la=round(float(i.lat), 4), lo=round(float(i.lon), 4), d=mwc.idxmax(), S=S,
            pr=clean(pr.min()) if len(pr.dropna()) else None, lr=clean(rr.max()) if len(rr.dropna()) else None,
            u=[[str(x['Generator ID']), x.cls, round(float(x.mw), 1), clean(x.oy), code[x.status], clean(x.ry)]
               for _, x in uu.iterrows()],
            g=sig))

    docs = ROOT / 'docs'
    with open(docs / 'plants.json', 'w') as f:
        f.write('[\n' + ',\n'.join(json.dumps(x, separators=(',', ':'), default=clean) for x in plants) + '\n]')
    pd.DataFrame([dict(eia_plant_id=x['i'], plant_name=x['n'], state=x['s'], operator=x['o'], latitude=x['la'],
                       longitude=x['lo'], dominant_fuel_pm=x['d'], status=x['S'],
                       signals='; '.join(sorted({g[0] for g in x['g']}))) for x in plants]
                 ).to_csv(ROOT / 'data/processed/plants.csv', index=False)

    cases = pd.read_csv(ROOT / 'data/curated/repurposing_cases.csv')
    json.dump([dict(id=int(c.eia_plant_id), f=c.pathway_family, p=c.pathway, s=c.stage, note=c.note, src=c.source_url)
               for c in cases.itertuples()], open(docs / 'cases.json', 'w'), separators=(',', ':'))
    json.dump(life, open(docs / 'lifespans.json', 'w'))
    print(f'{len(plants)} plants, {len(U)} units, {sum(1 for x in plants if x["g"])} with EIA signals, {len(cases)} curated cases')


if __name__ == '__main__':
    main()
