"""
Atmosphere data for the animations of tropical rain and the Pacific jet stream.

Rain (mm per day, daily, 0.25°, 60°S–60°N), NOAA CPC Morphing Technique (CMORPH):
  * CDR v1.0, 1998 to the recent past, NOAA NCEI;
  * interim CDR (ICDR), a rolling archive of recent months to yesterday, NOAA CPC.
Normal rain: GPCP v2.3 monthly long-term mean, 1991–2020 (2.5°), NOAA PSL.

Upper-level wind at 200 hPa (about 12 km up), u and v in m/s:
  * NCEP/NCAR Reanalysis 1 daily means (2.5°), NOAA PSL, for past winters and the 1991–2020 normal
    (monthly long-term mean). The reanalysis files at PSL end in March 2026;
  * NCEP GFS analysis (00 UTC, 1°), NOAA Open Data Dissemination (AWS), for the current season,
    interpolated to the reanalysis grid.

Everything is cached under data/ and re-used; pass refresh=True to fetch again.
"""
from __future__ import annotations

import datetime as dt
from pathlib import Path

import numpy as np
import pandas as pd
import requests
import xarray as xr

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"

CMORPH_CDR = ("https://www.ncei.noaa.gov/data/cmorph-high-resolution-global-precipitation-estimates/access/daily/"
              "0.25deg/{d:%Y}/{d:%m}/CMORPH_V1.0_ADJ_0.25deg-DLY_00Z_{d:%Y%m%d}.nc")
CMORPH_ICDR = ("https://ftp.cpc.ncep.noaa.gov/precip/CMORPH_RT/ICDR/0.25deg-DLY_00Z/"
               "CMORPH_V0.x_ADJ_0.25deg-DLY_00Z_{d:%Y%m%d}.nc")
GPCP_LTM = "https://psl.noaa.gov/thredds/dodsC/Datasets/gpcp/precip.mon.ltm.1991-2020.nc"
R1_DAILY = "https://psl.noaa.gov/thredds/dodsC/Datasets/ncep.reanalysis.dailyavgs/pressure/{var}.{year}.nc"
R1_LTM = "https://psl.noaa.gov/thredds/dodsC/Datasets/ncep.reanalysis.derived/pressure/{var}.mon.ltm.1991-2020.nc"
GFS = "https://noaa-gfs-bdp-pds.s3.amazonaws.com/gfs.{d:%Y%m%d}/00/atmos/gfs.t00z.pgrb2.1p00.{kind}"


def _session():
    s = requests.Session()
    s.headers["User-Agent"] = "enso-viz (public NOAA data figures)"
    return s


# ---------------------------------------------------------------------------------------------
# Rain
# ---------------------------------------------------------------------------------------------
def _coarsen_cmorph(path, lat=(-30, 30), lon=(90, 290), factor=4):
    """Daily CMORPH file -> (lat, lon, rain) on a 1° grid over the box (block means)."""
    with xr.open_dataset(path, decode_times=False) as d:
        la = d["lat_bounds"].values.mean(1)
        lo = d["lon_bounds"].values.mean(1)
        r = d["cmorph"].values[0]
    i = (la > lat[0]) & (la < lat[1])
    j = (lo > lon[0]) & (lo < lon[1])
    r, la, lo = r[np.ix_(i, j)], la[i], lo[j]
    ny, nx = len(la) // factor * factor, len(lo) // factor * factor
    r = r[:ny, :nx].reshape(ny // factor, factor, nx // factor, factor)
    with np.errstate(invalid="ignore"):
        r = np.nanmean(r, axis=(1, 3))
    return la[:ny].reshape(-1, factor).mean(1), lo[:nx].reshape(-1, factor).mean(1), r.astype("float32")


def cmorph_daily(start, end, refresh=False):
    """Daily rain (mm/day) on 1° over 30°S–30°N, 90°E–70°W as a DataArray (time, lat, lon).
    Days that cannot be fetched are left out."""
    out_dir = DATA / "cmorph"
    out_dir.mkdir(parents=True, exist_ok=True)
    s = _session()
    fields, times, grid = [], [], None
    for d in pd.date_range(start, end):
        npz = out_dir / f"rain_1deg_{d:%Y%m%d}.npz"
        if refresh or not npz.exists():
            raw = out_dir / f"raw_{d:%Y%m%d}.nc"
            ok = False
            for url in ((CMORPH_ICDR, CMORPH_CDR) if d.year >= 2026 else (CMORPH_CDR, CMORPH_ICDR)):
                try:
                    r = s.get(url.format(d=d), timeout=90)
                except requests.RequestException:
                    continue
                if r.status_code == 200 and r.content[:3] in (b"\x89HD", b"CDF"):
                    raw.write_bytes(r.content)
                    ok = True
                    break
            if not ok:
                continue
            la, lo, rr = _coarsen_cmorph(raw)
            np.savez_compressed(npz, lat=la, lon=lo, rain=rr)
            raw.unlink()
        z = np.load(npz)
        grid = (z["lat"], z["lon"])
        fields.append(z["rain"])
        times.append(d)
    if not fields:
        raise RuntimeError(f"No CMORPH rain between {start} and {end}")
    return xr.DataArray(np.stack(fields), coords=dict(time=times, lat=grid[0], lon=grid[1]),
                        dims=("time", "lat", "lon"), name="rain")


def gpcp_normal(refresh=False):
    """1991–2020 monthly mean rain (mm/day), GPCP v2.3, 30°S–30°N, 90°E–70°W: (month 1..12, lat, lon)."""
    path = DATA / "gpcp_ltm_1991_2020.nc"
    if refresh or not path.exists():
        with xr.open_dataset(GPCP_LTM, decode_times=False) as d:
            p = d["precip"].sel(lat=slice(30, -30) if d.lat[0] > d.lat[-1] else slice(-30, 30),
                                lon=slice(90, 290)).load()
        p = p.rename(time="month").assign_coords(month=np.arange(1, 13)).sortby("lat")
        p.to_netcdf(path)
    return xr.open_dataarray(path).load()


# ---------------------------------------------------------------------------------------------
# Upper-level wind (200 hPa)
# ---------------------------------------------------------------------------------------------
BOX = dict(lat=(-5, 75), lon=(100, 270))


def _r1_box(da):
    lat = slice(BOX["lat"][1], BOX["lat"][0]) if da.lat[0] > da.lat[-1] else slice(*BOX["lat"])
    return da.sel(level=200, lat=lat, lon=slice(*BOX["lon"])).sortby("lat")


def r1_daily_200(year, refresh=False):
    """NCEP/NCAR Reanalysis 1 daily-mean u, v at 200 hPa for one year (Dataset: u, v)."""
    path = DATA / "jet" / f"r1_200hPa_{year}.nc"
    path.parent.mkdir(parents=True, exist_ok=True)
    if refresh or not path.exists():
        parts = {}
        for var, key in (("uwnd", "u"), ("vwnd", "v")):
            with xr.open_dataset(R1_DAILY.format(var=var, year=year)) as d:
                parts[key] = _r1_box(d[var]).load().drop_vars("level")
        xr.Dataset(parts).to_netcdf(path)
    return xr.open_dataset(path).load()


def r1_normal_200(refresh=False):
    """1991–2020 monthly mean u, v at 200 hPa (Dataset with dim month 1..12)."""
    path = DATA / "jet" / "r1_200hPa_ltm_1991_2020.nc"
    path.parent.mkdir(parents=True, exist_ok=True)
    if refresh or not path.exists():
        parts = {}
        for var, key in (("uwnd", "u"), ("vwnd", "v")):
            with xr.open_dataset(R1_LTM.format(var=var), decode_times=False) as d:
                x = _r1_box(d[var]).load().drop_vars("level")
            parts[key] = x.rename(time="month").assign_coords(month=np.arange(1, 13))
        xr.Dataset(parts).to_netcdf(path)
    return xr.open_dataset(path).load()


def _gfs_fields(d, s):
    """(u, v) DataArrays at 200 hPa from the GFS 00 UTC analysis of day d, fetched by byte range."""
    for kind in ("anl", "f000"):
        base = GFS.format(d=d, kind=kind)
        r = s.get(base + ".idx", timeout=60)
        if r.status_code != 200:
            continue
        lines = r.text.strip().splitlines()
        rec = [ln.split(":") for ln in lines]
        out = {}
        for k, row in enumerate(rec):
            if row[3] in ("UGRD", "VGRD") and row[4] == "200 mb":
                start = int(row[1])
                stop = int(rec[k + 1][1]) - 1 if k + 1 < len(rec) else ""
                g = s.get(base, headers={"Range": f"bytes={start}-{stop}"}, timeout=120)
                g.raise_for_status()
                out[row[3]] = g.content
        if len(out) == 2:
            return out
    return None


def gfs_daily_200(start, end, refresh=False):
    """GFS 00 UTC analysis u, v at 200 hPa, interpolated to the Reanalysis 1 grid (Dataset: u, v)."""
    out_dir = DATA / "jet" / "gfs"
    out_dir.mkdir(parents=True, exist_ok=True)
    grid = r1_normal_200()
    s = _session()
    days = []
    for d in pd.date_range(start, end):
        nc = out_dir / f"gfs_200hPa_{d:%Y%m%d}.nc"
        if refresh or not nc.exists():
            got = _gfs_fields(d, s)
            if got is None:
                continue
            parts = {}
            for name, key in (("UGRD", "u"), ("VGRD", "v")):
                tmp = out_dir / f"_tmp_{key}.grib2"
                tmp.write_bytes(got[name])
                with xr.open_dataset(tmp, engine="cfgrib", backend_kwargs=dict(indexpath="")) as g:
                    f = list(g.data_vars.values())[0].load()
                tmp.unlink()
                f = f.rename(latitude="lat", longitude="lon").sortby("lat")
                parts[key] = f.interp(lat=grid["lat"], lon=grid["lon"]).drop_vars(
                    [c for c in f.coords if c not in ("lat", "lon")], errors="ignore")
            xr.Dataset(parts).expand_dims(time=[d]).to_netcdf(nc)
        days.append(nc)
    if not days:
        raise RuntimeError(f"No GFS analyses between {start} and {end}")
    return xr.open_mfdataset(days, combine="by_coords").load()


def wind_200(start, end, refresh=False):
    """Daily u, v at 200 hPa from start to end: the reanalysis where it has data, GFS after."""
    start, end = pd.Timestamp(start), pd.Timestamp(end)
    parts = []
    r1_end = pd.Timestamp("2026-03-17")
    if start <= r1_end:
        ds = xr.concat([r1_daily_200(y, refresh) for y in range(start.year, min(end, r1_end).year + 1)], "time")
        parts.append(ds.sel(time=slice(start, min(end, r1_end))))
    if end > r1_end:
        parts.append(gfs_daily_200(max(start, r1_end + pd.Timedelta(days=1)), end, refresh))
    return xr.concat(parts, "time") if len(parts) > 1 else parts[0]


def interp_month_normal(clim, date):
    """Linear interpolation of a 12-month climatology (dim 'month') to a calendar date (mid-month anchors)."""
    date = pd.Timestamp(date)
    mid = date.replace(day=15)
    m = date.month
    if date >= mid:
        m2 = m % 12 + 1
        nxt = mid + pd.DateOffset(months=1)
        f = (date - mid) / (nxt - mid)
        return (1 - f) * clim.sel(month=m) + f * clim.sel(month=m2)
    prv = mid - pd.DateOffset(months=1)
    m0 = (m - 2) % 12 + 1
    f = (date - prv) / (mid - prv)
    return (1 - f) * clim.sel(month=m0) + f * clim.sel(month=m)


def yesterday():
    return pd.Timestamp(dt.date.today() - dt.timedelta(days=1))
