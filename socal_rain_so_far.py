"""
SoCal rain so far: rain since 1 October at Los Angeles and San Diego this season, against the
1991–2020 normal (mean and middle half of seasons) and the three very strong El Niño winters
1982/1983, 1997/1998 and 2015/2016. Updates with every GHCN-Daily refresh.

    python socal_rain_so_far.py
    python socal_rain_so_far.py --refresh       # re-download the station records
"""
import argparse

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from enso_common import FIG_DIR, COLORS, add_source, add_title, apply_style, join_and, save
from enso_socal import RAIN_NOTES, RAIN_STATIONS, load_station

NORMAL = (1991, 2020)                                   # seasons (labelled by the year they end)
PAST = {1983: "#3987e5", 1998: "#199e70", 2016: "#c98500"}   # very strong El Niño winters, site colours
MM_PER_IN = 25.4
SHOW_DAYS = 243                                         # 1 Oct to 31 May: almost all of the season's rain
PLACES = ["Los Angeles", "San Diego"]


def season_curves(daily, seasons):
    """{season: cumulative rain (in) by day of season (0 = 1 Oct)}; seasons with a gap of more than
    five days in Oct–May are left out (a missing winter day can hide a storm)."""
    pr = daily["PRCP"]
    out = {}
    for s in seasons:
        start = pd.Timestamp(f"{s - 1}-10-01")
        days = pd.date_range(start, periods=SHOW_DAYS)
        x = pr.reindex(days)
        last = x.last_valid_index()
        if last is None:
            continue
        upto = x.loc[:last]
        if upto.isna().sum() > 5:
            continue
        out[s] = (upto.fillna(0).cumsum() / MM_PER_IN).to_numpy()
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--season", type=int, default=2027, help="current season (year it ends)")
    ap.add_argument("--theme", choices=["dark", "light"], default="dark")
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--out", default=str(FIG_DIR / "socal" / "socal_rain_so_far.png"))
    args = ap.parse_args()
    apply_style(args.theme)

    fig, axes = plt.subplots(1, 2, figsize=(14, 6.4), sharey=False)
    fig.subplots_adjust(left=0.06, right=0.985, top=0.80, bottom=0.12, wspace=0.12)
    summary, alt = [], []
    for ax, name in zip(axes, PLACES):
        daily = load_station(RAIN_STATIONS[name], args.refresh)
        normal = season_curves(daily, range(NORMAL[0], NORMAL[1] + 1))
        full = np.array([c for c in normal.values() if len(c) == SHOW_DAYS])
        mean, q25, q75 = full.mean(0), np.percentile(full, 25, 0), np.percentile(full, 75, 0)
        x = np.arange(SHOW_DAYS)
        ax.fill_between(x, q25, q75, color=COLORS["neutral"], alpha=0.28, lw=0)
        ax.plot(x, mean, color=COLORS["text_2"], lw=1.6, ls=(0, (5, 3)))
        past = season_curves(daily, PAST)
        for s, col in PAST.items():
            if s in past:
                ax.plot(np.arange(len(past[s])), past[s], color=col, lw=2)
        now = season_curves(daily, [args.season]).get(args.season)
        top = max(full.max(), *(c.max() for c in past.values()))
        if now is not None:
            d = len(now) - 1
            last = pd.Timestamp(f"{args.season - 1}-10-01") + pd.Timedelta(days=d)
            ax.plot(np.arange(len(now)), now, color=COLORS["el_nino"], lw=3.2, zorder=5)
            ax.plot(d, now[-1], "o", color=COLORS["el_nino"], ms=8, mec=COLORS["surface"], mew=1.5, zorder=6)
            pct = 100 * now[-1] / mean[d] if mean[d] > 0.05 else np.nan
            # in the upper left, which early-season curves never reach
            ax.text(0.025, 0.96, f"{args.season - 1}/{args.season} so far: {now[-1]:.2f} in to {last:%-d %b}"
                    + (f"\n{pct:.0f}% of the average for this date" if np.isfinite(pct) else "")
                    + f"\nAverage by 31 May: {mean[-1]:.1f} in",
                    transform=ax.transAxes, ha="left", va="top", fontsize=12, fontweight="bold",
                    color=COLORS["el_nino"], linespacing=1.4)
            summary.append(f"{name} {now[-1]:.2f} in")
            alt.append(f"{name}: {now[-1]:.2f} inches from 1 October to {last:%-d %B}, against a 1991–2020 average of "
                       f"{mean[d]:.2f} inches by that date and {mean[-1]:.2f} inches by 31 May")
        # month ticks
        starts = pd.date_range("2001-10-01", "2002-05-01", freq="MS")
        ax.set_xticks([(m - pd.Timestamp("2001-10-01")).days for m in starts], [f"{m:%b}" for m in starts])
        ax.set_xlim(0, SHOW_DAYS - 1)
        ax.set_ylim(0, top * 1.12)
        ax.yaxis.grid(True)
        ax.set_axisbelow(True)
        ax.set_title(name, fontsize=15, fontweight="bold", loc="left", pad=22)
        ax.text(0, 1.015, RAIN_NOTES[name], transform=ax.transAxes, fontsize=11, color=COLORS["text_2"],
                va="bottom")
    axes[0].set_ylabel("Rain since 1 October (inches)")
    handles = [Line2D([], [], color=COLORS["el_nino"], lw=3.2, label=f"{args.season - 1}/{args.season}"),
               *[Line2D([], [], color=c, lw=2, label=f"{s - 1}/{s}") for s, c in PAST.items()],
               Line2D([], [], color=COLORS["text_2"], lw=1.6, ls=(0, (5, 3)), label=f"{NORMAL[0]}–{NORMAL[1]} average"),
               Patch(color=COLORS["neutral"], alpha=0.28, label="Middle half of 1991–2020 seasons")]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.055, 0.985), ncol=6, fontsize=11.5,
               labelcolor=COLORS["text_2"], frameon=False, columnspacing=1.4, handlelength=1.8)

    add_title(fig, "Rain so far this season: Los Angeles and San Diego",
              f"Rain since 1 October {args.season - 1}: " + join_and(summary) + ".")
    add_source(fig, "Data: NOAA NCEI GHCN-Daily station records (daily precipitation), seasons from 1 October; "
               f"normal = {NORMAL[0]}–{NORMAL[1]} (mean and 25th–75th percentiles of seasons). "
               "Seasons with more than five missing days left out.")
    save(fig, args.out,
         alt="Two charts of rain accumulated since 1 October at Los Angeles and San Diego, for this season, the "
             "1982/1983, 1997/1998 and 2015/2016 El Niño winters and the 1991–2020 normal. " + "; ".join(alt) + ".")


if __name__ == "__main__":
    main()
