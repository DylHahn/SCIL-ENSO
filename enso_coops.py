"""
NOAA CO-OPS (Tides and Currents) water levels for one tide gauge, cached in data/coops/.

All heights are in feet above mean higher high water (MHHW), the average height of the daily
higher high tide, which is the reference NOAA uses for high-tide flooding.

  hourly(station)          verified hourly heights; months not yet verified are filled from the
                           preliminary 6-minute record, sampled on the hour (as NOAA's hourly product)
  predictions(station, a, b, interval)   astronomical tide predictions ("h" hourly, "hilo" highs/lows)
  flood_threshold(station) NOAA's minor high-tide flooding level, ft above MHHW
"""
import io
import json
import time
import urllib.parse
import urllib.request

import pandas as pd

from enso_common import HERE

COOPS_DIR = HERE / "data" / "coops"
API = "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter"
MDAPI = "https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/{station}/{what}.json"


def _get(url, tries=4):
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read().decode()
        except OSError:
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def _query(station, product, begin, end, **extra):
    """CSV rows from the CO-OPS data API as a DataFrame (empty if NOAA has no data for the span)."""
    q = dict(station=station, product=product, begin_date=f"{begin:%Y%m%d %H:%M}", end_date=f"{end:%Y%m%d %H:%M}",
             datum="MHHW", units="english", time_zone="lst_ldt", format="csv", application="enso_viz", **extra)
    text = _get(API + "?" + urllib.parse.urlencode(q))
    if "Error" in text[:200] or "No data" in text[:300]:
        return pd.DataFrame()
    d = pd.read_csv(io.StringIO(text), skipinitialspace=True)
    d.columns = [c.strip() for c in d.columns]
    d["Date Time"] = pd.to_datetime(d["Date Time"])
    return d.set_index("Date Time")


def flood_threshold(station):
    """NOAA's minor (nuisance) high-tide flooding level in ft above MHHW."""
    levels = json.loads(_get(MDAPI.format(station=station, what="floodlevels")))
    datums = json.loads(_get(MDAPI.format(station=station, what="datums")))
    mhhw = next(x["value"] for x in datums["datums"] if x["name"] == "MHHW")
    return levels["nos_minor"] - mhhw


def _year_file(station, year):
    return COOPS_DIR / f"{station}_hourly_{year}.csv"


def hourly(station, first_year, refresh=False):
    """Hourly water level (ft above MHHW) from 1 January `first_year` to the latest observation."""
    COOPS_DIR.mkdir(parents=True, exist_ok=True)
    today = pd.Timestamp.today().normalize()
    parts = []
    for y in range(first_year, today.year + 1):
        path = _year_file(station, y)
        complete = y < today.year - 1 or (y == today.year - 1 and today.month > 3)   # verified by now
        if path.exists() and not (refresh and not complete):
            s = pd.read_csv(path, index_col=0, parse_dates=True).iloc[:, 0]
        else:
            print(f"Downloading NOAA CO-OPS hourly heights, station {station}, {y} ...", flush=True)
            halves = []                                  # two requests: a leap year exceeds NOAA's 365-day limit
            for a, b in ((f"{y}-01-01", f"{y}-06-30 23:00"), (f"{y}-07-01", f"{y}-12-31 23:00")):
                if pd.Timestamp(a) > today:
                    continue
                d = _query(station, "hourly_height", pd.Timestamp(a), min(pd.Timestamp(b), today))
                if len(d):
                    halves.append(d["Water Level"])
            s = pd.concat(halves) if halves else pd.Series(dtype=float, name="Water Level")
            s.to_frame().to_csv(path)
        parts.append(s)
    h = pd.concat(parts).dropna()
    h = h[~h.index.duplicated()].sort_index()
    # months NOAA has not yet verified: preliminary 6-minute data, sampled on the hour
    start = (h.index.max() + pd.Timedelta(hours=1)) if len(h) else pd.Timestamp(f"{today.year}-01-01")
    prelim = COOPS_DIR / f"{station}_preliminary.csv"
    if refresh or not prelim.exists():
        chunks, a = [], start
        while a < today + pd.Timedelta(days=1):
            b = min(a + pd.Timedelta(days=30), today + pd.Timedelta(days=1))
            print(f"Downloading NOAA CO-OPS preliminary water levels, {a:%Y-%m-%d} to {b:%Y-%m-%d} ...", flush=True)
            d = _query(station, "water_level", a, b)
            if len(d):
                chunks.append(d["Water Level"])
            a = b
        p = pd.concat(chunks) if chunks else pd.Series(dtype=float, name="Water Level")
        p = p[p.index.minute == 0]
        p.to_frame().to_csv(prelim)
    p = pd.read_csv(prelim, index_col=0, parse_dates=True).iloc[:, 0]
    p = p[p.index > h.index.max()] if len(h) else p
    out = pd.concat([h, p]).dropna()
    return out[~out.index.duplicated()].sort_index()


def predictions(station, begin, end, interval="h"):
    """Astronomical tide predictions (ft above MHHW): hourly ("h") or highs and lows ("hilo")."""
    parts, a = [], pd.Timestamp(begin)
    while a < pd.Timestamp(end):
        b = min(a + pd.Timedelta(days=360), pd.Timestamp(end))
        d = _query(station, "predictions", a, b, interval=interval)
        if len(d):
            parts.append(d)
        a = b + pd.Timedelta(minutes=1)
    d = pd.concat(parts)
    d = d[~d.index.duplicated()]
    return (d["Prediction"], d["Type"]) if interval == "hilo" else d["Prediction"]
