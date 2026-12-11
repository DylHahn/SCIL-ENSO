"""
Animation — Where the tropical Pacific rains: 2026 against 2015 and the normal

Rain over the tropical Indo-Pacific (30°S–30°N, 90°E–70°W) as a 30-day mean, from the end of
March to the latest day, for 2026, for the same dates in 2015 (the onset year of the 2015/2016
El Niño) and for the 1991–2020 normal. A chart below follows rain in the Niño 3.4 region
(5°S–5°N, 170°W–120°W), where heavy rain normally does not fall.

Rain: NOAA CPC CMORPH (CDR for 2015, interim CDR for 2026), 0.25° shown at 1°.
Normal: GPCP v2.3 monthly 1991–2020 mean (2.5°), interpolated to each date.

    python anim_tropical_rain.py
"""
import argparse

import numpy as np
import pandas as pd
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle

from enso_anim import AnimationFrames
from enso_atmos import cmorph_daily, gpcp_normal, interp_month_normal, yesterday
from enso_common import FIG_DIR, COLORS, NINO_BOXES, add_source, add_title, apply_style

LEVELS = [0, 1, 2, 4, 6, 8, 10, 13, 16, 20]
WINDOW = 30                                  # days in each mean
BOX = NINO_BOXES["Niño 3.4"]
PAST_COLOR = "#c98500"                       # 2015/2016, as on the other figures


def rain_cmap(base):
    """Dry is the page colour, heavy rain is bright: light blues to deep violet."""
    import matplotlib as mpl
    seq = mpl.colormaps["YlGnBu"](np.linspace(0.15, 1.0, len(LEVELS) - 1))
    return ListedColormap([base] + [tuple(c) for c in seq])


def box_mean(da, lat, lon):
    sub = da.sel(lat=slice(*lat), lon=slice(*lon))
    w = np.cos(np.deg2rad(sub["lat"]))
    return float((sub * w).sum() / (w * sub.notnull()).sum())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--year", type=int, default=2026)
    ap.add_argument("--compare", type=int, default=2015)
    ap.add_argument("--step", type=int, default=3, help="days between frames")
    ap.add_argument("--theme", choices=["dark", "light"], default="dark")
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--out", default=str(FIG_DIR / "anim" / "anim_tropical_rain.png"))
    args = ap.parse_args()

    import cartopy.crs as ccrs
    import cartopy.feature as cfeature

    apply_style(args.theme)
    first = pd.Timestamp(f"{args.year}-03-01")
    cur = cmorph_daily(first, yesterday(), args.refresh)
    latest = pd.Timestamp(cur["time"].values[-1])
    off = pd.DateOffset(years=args.year - args.compare)
    past = cmorph_daily(first - off, latest - off, args.refresh)
    clim = gpcp_normal(args.refresh)

    ends = pd.date_range(first + pd.Timedelta(days=WINDOW - 1), latest, freq=f"{args.step}D")
    if ends[-1] != latest:
        ends = ends.append(pd.DatetimeIndex([latest]))

    def window(da, end):
        return da.sel(time=slice(end - pd.Timedelta(days=WINDOW - 1), end)).mean("time")

    def normal_at(end):                       # mean of the daily-interpolated normal over the window
        days = pd.date_range(end - pd.Timedelta(days=WINDOW - 1), end, freq="5D")
        return sum(interp_month_normal(clim, d) for d in days) / len(days)

    # box series for the chart, every day
    all_ends = pd.date_range(ends[0], latest)
    series = {
        "now": np.array([box_mean(window(cur, e), BOX["lat"], BOX["lon"]) for e in all_ends]),
        "past": np.array([box_mean(window(past, e - off), BOX["lat"], BOX["lon"]) for e in all_ends]),
        "normal": np.array([box_mean(normal_at(e), BOX["lat"], BOX["lon"]) for e in all_ends]),
    }

    pc = ccrs.PlateCarree()
    proj = ccrs.PlateCarree(central_longitude=190)
    fig = plt.figure(figsize=(13, 14.4))
    cmap = rain_cmap(COLORS["surface_2"])
    norm = BoundaryNorm(LEVELS, cmap.N, extend="max")
    rows = [(f"{args.year}", cur), (f"{args.compare} (the 2015/2016 El Niño)", past), ("Normal (1991–2020)", None)]
    meshes, axes = [], []
    for k, (label, _) in enumerate(rows):
        ax = fig.add_axes([0.06, 0.665 - k * 0.215, 0.83, 0.205], projection=proj)
        ax.set_extent([90, 290, -30, 30], crs=pc)
        g = clim if label.startswith("Normal") else cur
        lon, lat = g["lon"].values, g["lat"].values
        mesh = ax.pcolormesh(lon, lat, np.zeros((len(lat), len(lon))), cmap=cmap, norm=norm, shading="nearest",
                             transform=pc, rasterized=True, zorder=1)
        ax.add_feature(cfeature.COASTLINE, edgecolor=COLORS["text_2"], linewidth=0.6, zorder=3)
        ax.plot([180, 180], [-30, 30], color=COLORS["muted"], lw=0.9, ls=(0, (4, 3)), transform=pc, zorder=3)
        ax.plot([90, 290], [0, 0], color=COLORS["muted"], lw=0.6, ls=(0, (2, 3)), transform=pc, zorder=3)
        (la0, la1), (lo0, lo1) = BOX["lat"], BOX["lon"]
        ax.add_patch(Rectangle((lo0, la0), lo1 - lo0, la1 - la0, fill=False, ec=COLORS["el_nino"], lw=1.8,
                               transform=pc, zorder=4))
        ax.text(0.008, 0.93, label, transform=ax.transAxes, fontsize=14, fontweight="bold", color=COLORS["text"],
                va="top", zorder=5, bbox=dict(facecolor=COLORS["surface"], alpha=0.8, edgecolor="none", pad=3))
        if k == 0:
            ax.text(181.5, -27, "Date line", fontsize=11, fontweight="bold", color="white", transform=pc, zorder=5, bbox=dict(facecolor="black", alpha=0.6, edgecolor="none", pad=2))
            ax.text(lo0 + 1, la1 + 1.5, "Niño 3.4", fontsize=11, fontweight="bold", color="white",
                    transform=pc, zorder=5, bbox=dict(facecolor="black", alpha=0.6, edgecolor="none", pad=2))
            ax.text(118, 3, "Indonesia", fontsize=11, fontweight="bold", color="white", transform=pc,
                    zorder=5, ha="center", bbox=dict(facecolor="black", alpha=0.6, edgecolor="none", pad=2))
            ax.text(287, -12, "South\nAmerica", fontsize=11, fontweight="bold", color="white", transform=pc,
                    zorder=5, ha="right", bbox=dict(facecolor="black", alpha=0.6, edgecolor="none", pad=2))
        meshes.append(mesh)
        axes.append(ax)
    cax = fig.add_axes([0.905, 0.25, 0.014, 0.62])
    cb = fig.colorbar(meshes[0], cax=cax, extend="max", ticks=LEVELS)
    cb.set_label("Rain, 30-day mean (mm per day)", fontsize=12)
    cb.ax.tick_params(labelsize=10.5)
    date = fig.text(0.89, 0.882, "", ha="right", va="bottom", fontsize=16, fontweight="bold", color=COLORS["text"])

    # chart: rain in the Niño 3.4 region
    bx = fig.add_axes([0.06, 0.05, 0.83, 0.135])
    bx.plot(all_ends, series["normal"], color=COLORS["text_2"], lw=1.6, ls=(0, (5, 3)), zorder=2)
    l_past = bx.plot([], [], color=PAST_COLOR, lw=2.2, zorder=3)[0]
    l_now = bx.plot([], [], color=COLORS["el_nino"], lw=3, zorder=4)[0]
    dot = bx.plot([], [], "o", color=COLORS["el_nino"], ms=7, mec=COLORS["surface"], mew=1.3, zorder=5)[0]
    bx.set_xlim(all_ends[0], pd.Timestamp(f"{args.year}-12-31"))
    top = max(s.max() for s in series.values())
    bx.set_ylim(0, top * 1.15)
    bx.set_ylabel("mm per day")
    bx.yaxis.grid(True)
    bx.set_axisbelow(True)
    bx.xaxis.set_major_locator(mdates.MonthLocator())
    bx.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
    bx.set_title("Rain in the Niño 3.4 region, 30-day mean", fontsize=13, loc="left", pad=6)
    bx.legend(handles=[Line2D([], [], color=COLORS["el_nino"], lw=3, label=str(args.year)),
                       Line2D([], [], color=PAST_COLOR, lw=2.2, label=str(args.compare)),
                       Line2D([], [], color=COLORS["text_2"], lw=1.6, ls=(0, (5, 3)), label="1991–2020 normal")],
              loc="upper left", fontsize=11, frameon=False, labelcolor=COLORS["text_2"], ncol=3)

    n_now, n_norm = series["now"][-1], series["normal"][-1]
    add_title(fig, "Where the tropical Pacific rains",
              f"30-day mean rain to {latest:%-d %B %Y} against {args.compare} and the 1991–2020 normal. "
              f"Niño 3.4 region: {n_now:.1f} mm per day, against a normal of {n_norm:.1f}.")
    add_source(fig, "Data: NOAA CPC CMORPH satellite rain estimates (CDR and interim CDR, 0.25°, shown at 1°), via NOAA "
               "NCEI and CPC; normal: GPCP v2.3 monthly 1991–2020 mean (2.5°), NOAA PSL. The two datasets are made "
               "differently and can differ by 10–20%.")

    frames = AnimationFrames(fig, dpi=100)
    for i, e in enumerate(ends):
        vals = [window(cur, e).values, window(past, e - off).values, normal_at(e).values]
        for m, v in zip(meshes, vals):
            m.set_array(v.ravel())
        date.set_text(f"30 days to {e:%-d %B}")
        j = (e - all_ends[0]).days
        l_now.set_data(all_ends[:j + 1], series["now"][:j + 1])
        l_past.set_data(all_ends[:j + 1], series["past"][:j + 1])
        dot.set_data([e], [series["now"][j]])
        frames.grab(110 if i else 900)
    frames.durations[-1] = 4500
    frames.save(args.out, quality=80,
                alt=f"Animated maps of 30-day mean rain over the tropical Indian and Pacific Oceans from late March to "
                    f"{latest:%-d %B %Y}, for {args.year}, for the same dates in {args.compare} and for the 1991–2020 "
                    f"normal, with a chart of rain in the Niño 3.4 region. In the 30 days to {latest:%-d %B %Y} the "
                    f"Niño 3.4 region averaged {n_now:.1f} mm per day, against {series['past'][-1]:.1f} in "
                    f"{args.compare} and a normal of {n_norm:.1f}.")


if __name__ == "__main__":
    main()
