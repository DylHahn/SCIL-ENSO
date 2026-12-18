"""
Build the GODAS depth files (data/godas/godasClimatologyData_{depth}m.nc) from NOAA PSL's public yearly
GODAS files, for machines without the research project's copy (e.g. the GitHub Actions weekly update).

Each file holds monthly potential temperature (K, variable "deepTemp") at one depth (5, 15, ... 205 m),
20°S-20°N, 120°E-80°W, from 1980 through the last complete year: exactly NOAA's values, only cut out.
Existing files are extended with any missing complete years, so later runs download only new years.
The yearly downloads (~70 MB each) are deleted afterwards except the two most recent years.

    python scripts/build_godas_depth_files.py
"""
import datetime as dt
import sys
from pathlib import Path

import pandas as pd
import xarray as xr

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from enso_common import GODAS_DEPTHS, GODAS_DIR, GODAS_RAW_DIR, download_godas_year, godas_path  # noqa: E402

FIRST = 1980
LAT, LON = slice(-20, 20), slice(120, 280)


def cut(year):
    with xr.open_dataset(download_godas_year(year)) as ds:
        da = ds["pottmp"].sel(lat=LAT, lon=LON, level=[float(d) for d in GODAS_DEPTHS]).load()
    if da.sizes["time"] < 12:
        return None                                    # current, incomplete year: read from the yearly file
    return da


def main():
    GODAS_DIR.mkdir(parents=True, exist_ok=True)
    last_full = dt.date.today().year - 1
    have = None
    first = godas_path(GODAS_DIR, GODAS_DEPTHS[0])
    if first.exists():
        with xr.open_dataset(first) as ds:
            have = pd.Timestamp(ds["time"].values[-1]).year
    years = range(FIRST if have is None else have + 1, last_full + 1)
    if not years:
        print(f"GODAS depth files are complete through {have}.")
        return
    parts = [p for p in (cut(y) for y in years) if p is not None]
    if not parts:
        return
    new = xr.concat(parts, "time")
    for d in GODAS_DEPTHS:
        layer = new.sel(level=float(d)).drop_vars("level").rename("deepTemp")
        p = godas_path(GODAS_DIR, d)
        if p.exists():
            with xr.open_dataset(p) as ds:
                layer = xr.concat([ds["deepTemp"].load(), layer], "time")
        ds = layer.to_dataset()
        ds.attrs = {"source": "NOAA PSL GODAS pottmp", "depth_m": d,
                    "description": "Monthly potential temperature; not climatology or anomalies."}
        tmp = p.with_suffix(".part")
        ds.to_netcdf(tmp, encoding={"deepTemp": {"zlib": True, "complevel": 4, "dtype": "float32"}})
        tmp.replace(p)
    print(f"GODAS depth files now run {FIRST if have is None else have + 1}-{pd.Timestamp(new.time.values[-1]).year} "
          f"added ({len(GODAS_DEPTHS)} depths).")
    keep = {f"pottmp.{y}.nc" for y in (last_full, last_full + 1)}
    for f in GODAS_RAW_DIR.glob("pottmp.*.nc"):
        if f.name not in keep:
            f.unlink()


if __name__ == "__main__":
    main()
