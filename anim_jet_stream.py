"""
Animation — The Pacific jet stream in El Niño winters

Wind speed at 200 hPa (about 12 km up) over the North Pacific as a 30-day mean, from the end of
October to the end of March, for this winter (to the latest day), the very strong El Niño winters
of 1997/1998 and 2015/2016, and the 1991–2020 normal. Each panel gives the speed above Southern
California (32–36°N, 120–115°W).

Winds: NCEP/NCAR Reanalysis 1 daily means (2.5°) for past winters and the 1991–2020 monthly normal,
NOAA PSL; NCEP GFS 00 UTC analyses (1°, interpolated to 2.5°) for the current winter, NOAA Open
Data Dissemination.

    python anim_jet_stream.py
"""
import argparse

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm

from enso_anim import AnimationFrames
from enso_atmos import interp_month_normal, r1_normal_200, wind_200, yesterday
from enso_common import FIG_DIR, COLORS, add_source, add_title, apply_style

LEVELS = list(range(0, 80, 10))
WINDOW = 30
SOCAL = dict(lat=(32, 36), lon=(240, 245))
MPH = 2.23694


def speed(ds):
    return np.hypot(ds["u"], ds["v"])


def socal_speed(sp):
    sub = sp.sel(lat=slice(*SOCAL["lat"]), lon=slice(*SOCAL["lon"]))
    return float(sub.mean())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--winter", type=int, default=2027, help="current winter (year it ends)")
    ap.add_argument("--compare", type=int, nargs="+", default=[1998, 2016])
    ap.add_argument("--step", type=int, default=3, help="days between frames")
    ap.add_argument("--theme", choices=["dark", "light"], default="dark")
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--out", default=str(FIG_DIR / "anim" / "anim_jet_stream.png"))
    args = ap.parse_args()

    import cartopy.crs as ccrs
    import cartopy.feature as cfeature

    apply_style(args.theme)

    def season(w):                              # 1 October before the winter to 31 March
        return pd.Timestamp(f"{w - 1}-10-01"), pd.Timestamp(f"{w}-03-31")

    s0, s1 = season(args.winter)
    cur = wind_200(s0, min(s1, yesterday()), args.refresh)
    latest = pd.Timestamp(cur["time"].values[-1])
    pasts = {w: wind_200(*season(w), refresh=args.refresh) for w in args.compare}
    clim = r1_normal_200(args.refresh)
    lon, lat = clim["lon"].values, clim["lat"].values

    # frame dates on the current winter's calendar; past winters use the same day and month
    ends = pd.date_range(s0 + pd.Timedelta(days=WINDOW - 1), s1, freq=f"{args.step}D")
    if ends[-1] != s1:
        ends = ends.append(pd.DatetimeIndex([s1]))
    latest_end = max(e for e in ends if e <= latest) if latest < s1 else s1
    if latest < s1 and latest not in ends:
        ends = ends.append(pd.DatetimeIndex([latest])).sort_values()
        latest_end = latest

    def window(ds, end):
        return speed(ds.sel(time=slice(end - pd.Timedelta(days=WINDOW - 1), end)).mean("time"))

    def normal_at(end):
        days = pd.date_range(end - pd.Timedelta(days=WINDOW - 1), end, freq="5D")
        m = sum(interp_month_normal(clim, d) for d in days) / len(days)
        return speed(m)

    pc = ccrs.PlateCarree()
    proj = ccrs.PlateCarree(central_longitude=180)
    fig = plt.figure(figsize=(14, 7.6))
    cmap = plt.get_cmap("magma", len(LEVELS))
    norm = BoundaryNorm(LEVELS, cmap.N, extend="max")
    names = [f"{args.winter - 1}/{args.winter}"] + [f"{w - 1}/{w} (strong El Niño)" for w in args.compare] \
        + ["Normal (1991–2020)"]
    pos = [(0.04, 0.505), (0.505, 0.505), (0.04, 0.145), (0.505, 0.145)]
    panels = []
    for name, (x0, y0) in zip(names, pos):
        ax = fig.add_axes([x0, y0, 0.445, 0.34], projection=proj)
        ax.set_extent([110, 255, 10, 65], crs=pc)
        mesh = ax.pcolormesh(lon, lat, np.zeros((len(lat), len(lon))), cmap=cmap, norm=norm, shading="gouraud",
                             transform=pc, rasterized=True, zorder=1)
        ax.add_feature(cfeature.COASTLINE, edgecolor="white", linewidth=0.6, zorder=3)
        ax.add_feature(cfeature.STATES, edgecolor="#bbbbbb", linewidth=0.3, zorder=3)
        ax.plot(241.8, 34.05, marker="*", ms=13, color="white", mec="black", mew=0.8, transform=pc, zorder=5)
        ax.text(0.012, 0.965, name, transform=ax.transAxes, fontsize=13.5, fontweight="bold", color="white", va="top",
                zorder=6, bbox=dict(facecolor="black", alpha=0.55, edgecolor="none", pad=3))
        readout = ax.text(0.988, 0.035, "", transform=ax.transAxes, fontsize=12, fontweight="bold", color="white",
                          ha="right", va="bottom", zorder=6,
                          bbox=dict(facecolor="black", alpha=0.55, edgecolor="none", pad=3))
        panels.append((mesh, readout))
    cax = fig.add_axes([0.2, 0.075, 0.6, 0.02])
    cb = fig.colorbar(panels[0][0], cax=cax, orientation="horizontal", extend="max", ticks=LEVELS)
    cb.set_label("Wind speed about 12 km up (200 hPa), 30-day mean, m/s   (10 m/s ≈ 22 mph)", fontsize=12)
    cb.ax.tick_params(labelsize=10.5)
    date = fig.text(0.955, 0.865, "", ha="right", va="bottom", fontsize=16, fontweight="bold", color=COLORS["text"])
    from matplotlib.lines import Line2D
    fig.legend(handles=[Line2D([], [], ls="", marker="*", ms=13, color="white", mec="black", mew=0.8,
                               label="Los Angeles")], loc="lower left", bbox_to_anchor=(0.035, 0.855),
               frameon=False, fontsize=12.5, labelcolor=COLORS["text_2"], handletextpad=0.3)

    frames = AnimationFrames(fig, dpi=100)
    final = {}
    for i, e in enumerate(ends):
        e_now = min(e, latest)
        fields = [window(cur, e_now)] + [window(pasts[w], e - pd.DateOffset(years=args.winter - w))
                                         for w in args.compare] + [normal_at(e)]
        for (mesh, readout), f, nm in zip(panels, fields, names):
            mesh.set_array(f.values.ravel())
            v = socal_speed(f)
            readout.set_text(f"Above Southern California: {v:.0f} m/s ({v * MPH:.0f} mph)")
            if e == latest_end:
                final[nm] = v
        tail = "" if e <= latest else f"   ({names[0]}: latest data, to {latest:%-d %B})"
        date.set_text(f"30 days to {e:%-d %B}{tail}")
        frames.grab(110 if i else 900)
    frames.durations[-1] = 4500

    v_now, v_norm = final[names[0]], final[names[-1]]
    add_title(fig, "The Pacific jet stream in El Niño winters",
              f"30-day mean wind about 12 km up, October to March. Above Southern California, 30 days to "
              f"{latest:%-d %B %Y}: {v_now:.0f} m/s, against a normal of {v_norm:.0f} m/s for the date.")
    add_source(fig, "Data: NCEP/NCAR Reanalysis 1 (2.5°, daily means) for past winters and the 1991–2020 normal, NOAA "
               "PSL; NCEP GFS 00 UTC analyses (1°, shown at 2.5°) for the current winter, NOAA Open Data "
               "Dissemination.")
    frames.save(args.out, quality=80,
                alt="Animated maps of 30-day mean wind speed about 12 km up over the North Pacific from late October "
                    f"to March, for {names[0]} (to {latest:%-d %B %Y}), " + ", ".join(names[1:-1]) + " and the "
                    "1991–2020 normal. " + "; ".join(f"{n.split(' (')[0]}: {v:.0f} m/s above Southern California in "
                                                    f"the 30 days to {latest_end:%-d %B}" for n, v in final.items()) + ".")


if __name__ == "__main__":
    main()
