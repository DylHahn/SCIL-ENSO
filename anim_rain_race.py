"""
Animation — Rain season race: Los Angeles and San Diego

Rain since 1 October, drawn day by day from 1 October to 31 May, for this season (to the latest
day), the very strong El Niño winters of 1982/1983, 1997/1998 and 2015/2016, and the 1991–2020
normal (mean and middle half of seasons). Same data and rules as socal_rain_so_far.py.

    python anim_rain_race.py
"""
import argparse

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle

from enso_anim import AnimationFrames
from enso_common import FIG_DIR, COLORS, add_source, add_title, apply_style, join_and
from enso_socal import RAIN_NOTES, RAIN_STATIONS, load_station
from socal_rain_so_far import NORMAL, PAST, PLACES, SHOW_DAYS, season_curves


PAD = 34                                                 # days of room to the right for the labels


def place_heads(p, ends):
    """Label each past season's line at its head, nudged apart so labels never overlap."""
    gap = p["top"] * 0.065
    prev = -1e9
    for s, (k, y) in sorted(ends.items(), key=lambda e: e[1][1]):
        y2 = max(y, prev + gap)
        p["heads"][s].set_position((k + 3, y2))
        p["heads"][s].set_text(f"{y:.1f}")
        prev = y2


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--season", type=int, default=2027, help="current season (year it ends)")
    ap.add_argument("--step", type=int, default=2, help="days between frames")
    ap.add_argument("--theme", choices=["dark", "light"], default="dark")
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--out", default=str(FIG_DIR / "socal" / "anim_rain_race.png"))
    args = ap.parse_args()
    apply_style(args.theme)

    fig, axes = plt.subplots(1, 2, figsize=(14, 6.6))
    fig.subplots_adjust(left=0.06, right=0.985, top=0.78, bottom=0.12, wspace=0.12)
    x = np.arange(SHOW_DAYS)
    season_start = pd.Timestamp(f"{args.season - 1}-10-01")
    panels, summary, alt = [], [], []
    for ax, name in zip(axes, PLACES):
        daily = load_station(RAIN_STATIONS[name], args.refresh)
        normal = season_curves(daily, range(NORMAL[0], NORMAL[1] + 1))
        full = np.array([c for c in normal.values() if len(c) == SHOW_DAYS])
        mean, q25, q75 = full.mean(0), np.percentile(full, 25, 0), np.percentile(full, 75, 0)
        past = season_curves(daily, PAST)
        now = season_curves(daily, [args.season]).get(args.season)
        ax.fill_between(x, q25, q75, color=COLORS["neutral"], alpha=0.28, lw=0, zorder=1)
        ax.plot(x, mean, color=COLORS["text_2"], lw=1.6, ls=(0, (5, 3)), zorder=2)
        lines = {s: (ax.plot([], [], color=PAST[s], lw=2.2, zorder=3)[0], past[s]) for s in PAST if s in past}
        heads = {s: ax.text(0, 0, "", fontsize=11, fontweight="bold", color=PAST[s], va="center", zorder=6)
                 for s in lines}
        cover = Rectangle((0, -1), SHOW_DAYS, 1e3, color=COLORS["surface"], lw=0, zorder=2.5)
        ax.add_patch(cover)
        cur_line = ax.plot([], [], color=COLORS["el_nino"], lw=3.4, zorder=5)[0]
        cur_dot = ax.plot([], [], "o", color=COLORS["el_nino"], ms=8, mec=COLORS["surface"], mew=1.5, zorder=6)[0]
        box = ax.text(0.025, 0.96, "", transform=ax.transAxes, ha="left", va="top", fontsize=12.5, fontweight="bold",
                      color=COLORS["el_nino"], linespacing=1.4, zorder=7)
        top = max(full.max(), *(c.max() for c in past.values()))
        starts = pd.date_range("2001-10-01", "2002-05-01", freq="MS")
        ax.set_xticks([(m - pd.Timestamp("2001-10-01")).days for m in starts], [f"{m:%b}" for m in starts])
        ax.set_xlim(0, SHOW_DAYS + PAD)
        ax.set_ylim(0, top * 1.12)
        ax.yaxis.grid(True)
        ax.set_axisbelow(True)
        ax.set_title(name, fontsize=15, fontweight="bold", loc="left", pad=22)
        ax.text(0, 1.015, RAIN_NOTES[name], transform=ax.transAxes, fontsize=11, color=COLORS["text_2"], va="bottom")
        panels.append(dict(ax=ax, mean=mean, lines=lines, heads=heads, cover=cover, cur=(cur_line, cur_dot),
                           now=now, box=box, top=top))
        if now is not None:
            d = len(now) - 1
            last = season_start + pd.Timedelta(days=d)
            summary.append(f"{name} {now[-1]:.2f} in")
            alt.append(f"{name}: {now[-1]:.2f} inches by {last:%-d %B}, against a 1991–2020 average of {mean[d]:.2f} "
                       f"inches by that date; " + ", ".join(f"{s - 1}/{s} {c[-1]:.1f} inches by 31 May"
                                                             for s, (_, c) in lines.items()))
    axes[0].set_ylabel("Rain since 1 October (inches)")
    handles = [Line2D([], [], color=COLORS["el_nino"], lw=3.4, label=f"{args.season - 1}/{args.season}"),
               *[Line2D([], [], color=c, lw=2.2, label=f"{s - 1}/{s}") for s, c in PAST.items()],
               Line2D([], [], color=COLORS["text_2"], lw=1.6, ls=(0, (5, 3)), label=f"{NORMAL[0]}–{NORMAL[1]} average"),
               Patch(color=COLORS["neutral"], alpha=0.28, label="Middle half of 1991–2020 seasons")]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.055, 0.965), ncol=6, fontsize=11.5,
               labelcolor=COLORS["text_2"], frameon=False, columnspacing=1.4, handlelength=1.8)
    date = fig.text(0.985, 0.965, "", ha="right", va="top", fontsize=17, fontweight="bold", color=COLORS["text"])

    add_title(fig, "Rain season race: Los Angeles and San Diego",
              f"Rain since 1 October, drawn day by day. {args.season - 1}/{args.season} to date: "
              + join_and(summary) + ".")
    add_source(fig, "Data: NOAA NCEI GHCN-Daily station records (daily precipitation), seasons from 1 October; "
               f"normal = {NORMAL[0]}–{NORMAL[1]} (mean and 25th–75th percentiles of seasons). "
               "Seasons with more than five missing days left out.")

    frames = AnimationFrames(fig, dpi=100)
    days = list(range(0, SHOW_DAYS, args.step))
    if days[-1] != SHOW_DAYS - 1:
        days.append(SHOW_DAYS - 1)
    for d in days:
        date.set_text(f"{pd.Timestamp('2001-10-01') + pd.Timedelta(days=d):%-d %B}")
        for p in panels:
            p["cover"].set_x(d + 0.5)
            ends = {}
            for s, (ln, c) in p["lines"].items():
                k = min(d, len(c) - 1)
                ln.set_data(np.arange(k + 1), c[:k + 1])
                ends[s] = (k, c[k])
            place_heads(p, ends)
            now = p["now"]
            if now is not None:
                k = min(d, len(now) - 1)
                p["cur"][0].set_data(np.arange(k + 1), now[:k + 1])
                p["cur"][1].set_data([k], [now[k]])
                when = season_start + pd.Timedelta(days=k)
                pct = 100 * now[k] / p["mean"][k] if p["mean"][k] > 0.05 else np.nan
                txt = f"{args.season - 1}/{args.season}: {now[k]:.2f} in to {when:%-d %b}"
                if np.isfinite(pct) and k > 10:
                    txt += f"\n{pct:.0f}% of the average for that date"
                if d > k:
                    txt += "\n(latest data)"
                p["box"].set_text(txt)
        frames.grab(60 if d else 800)
    for p in panels:                                  # final frame: totals by 31 May
        for s, (_, c) in p["lines"].items():
            p["heads"][s].set_text(f"{c[-1]:.1f} in")
    frames.grab(5000)
    frames.durations[-2] = 60
    frames.save(args.out, quality=82,
                alt="Animated charts of rain accumulated since 1 October at Los Angeles and San Diego, drawn day by "
                    "day to 31 May, for this season, the 1982/1983, 1997/1998 and 2015/2016 El Niño winters and the "
                    "1991–2020 normal. " + "; ".join(alt) + ".")


if __name__ == "__main__":
    main()
