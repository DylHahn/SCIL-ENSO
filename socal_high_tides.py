"""
SoCal coast: high tides and minor coastal flooding at the San Diego tide gauge (NOAA 9410170).

(a) This season: the highest water level of each day so far, the predicted (astronomical) high tide for
    the coming weeks, and the same prediction raised by how far the water has run above the predicted
    tide over the past 30 days. NOAA's minor high-tide flooding level is marked.
(b) Days per season (July–June) with the water at or above that level, since 1950, coloured by the
    ENSO phase of the winter.

    python socal_high_tides.py
    python socal_high_tides.py --refresh
"""
import argparse

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from enso_common import FIG_DIR, COLORS, add_note, add_source, add_title, apply_style, save
from enso_coops import flood_threshold, hourly, predictions
from enso_socal import CATEGORIES, categorize, category_colors, winter_roni

STATION, NAME = "9410170", "San Diego"
FIRST = 1950                                   # first season starts July 1950
CM_PER_FT = 30.48
AHEAD = 50                                     # days of tide predictions shown
MIN_DAYS = 330                                 # a season counts only if this many days have data


def season_of(idx):
    """July–June season, labelled by the year in which it ends."""
    return idx.year + (idx.month >= 7)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--theme", choices=["dark", "light"], default="dark")
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--out", default=str(FIG_DIR / "socal" / "socal_high_tides.png"))
    args = ap.parse_args()
    apply_style(args.theme)
    cols = category_colors()

    thr = flood_threshold(STATION)
    h = hourly(STATION, FIRST, args.refresh)
    last = h.index.max()
    now_season = int(season_of(pd.DatetimeIndex([last]))[0])
    daily_max = h.groupby(h.index.normalize()).max()
    n_hours = h.groupby(h.index.normalize()).size()
    daily_max = daily_max[n_hours >= 20]                     # a day with most of its hours

    # (b) flood days per season
    flood = (daily_max >= thr).groupby(season_of(daily_max.index)).sum()
    have = daily_max.groupby(season_of(daily_max.index)).size()
    gaps = [y for y in range(FIRST + 1, now_season) if have.get(y, 0) < MIN_DAYS]       # too little data
    flood = flood[(flood.index > FIRST) & ((have >= MIN_DAYS) | (flood.index == now_season))]
    before = flood.drop(now_season, errors="ignore")
    most = int(before.max())
    djf = winter_roni(args.refresh)
    cats = {y: categorize(djf.get(y, np.nan)) for y in flood.index}

    # (a) this season: observed daily highs, predicted highs, and the recent extra height
    a0 = pd.Timestamp(f"{now_season - 1}-10-01")
    a1 = last.normalize() + pd.Timedelta(days=AHEAD)
    pred_h = predictions(STATION, last - pd.Timedelta(days=30), last)
    both = pd.concat([h, pred_h], axis=1, join="inner").dropna()
    extra = float((both.iloc[:, 0] - both.iloc[:, 1]).mean())                 # ft, past 30 days
    hi, kind = predictions(STATION, a0, a1, interval="hilo")
    pred_high = hi[kind == "H"].groupby(hi[kind == "H"].index.normalize()).max()
    obs = daily_max.loc[a0:]
    future = pred_high.loc[last.normalize() + pd.Timedelta(days=1):]

    fig = plt.figure(figsize=(14, 10.2))
    ax = fig.add_axes([0.07, 0.55, 0.86, 0.33])
    bx = fig.add_axes([0.07, 0.08, 0.86, 0.33])

    ax.plot(pred_high.index, pred_high.values, color=COLORS["text_2"], lw=1.1, alpha=0.8)
    ax.plot(obs.index, obs.values, color=COLORS["el_nino"], lw=2.2)
    over = obs[obs >= thr]
    ax.plot(over.index, over.values, "o", color=COLORS["el_nino"], ms=6, mec=COLORS["surface"], mew=1)
    ax.plot(future.index, future.values + extra, color=COLORS["el_nino"], lw=1.8, ls=(0, (4, 3)))
    ax.axhline(thr, color=COLORS["text"], lw=1.2)
    ax.axvline(last, color=COLORS["text_2"], lw=1, ls=(0, (1, 2)))
    ax.text(last + pd.Timedelta(days=1), 0.01, f"latest: {last:%-d %b %Y}", transform=ax.get_xaxis_transform(),
            fontsize=10.5, color=COLORS["text_2"], va="bottom")
    ax.set_xlim(a0, a1)
    ax.set_ylim(min(pred_high.min(), obs.min()) - 0.2, max(thr, (future + extra).max() if len(future) else thr, obs.max()) + 0.45)
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b\n%Y"))
    ax.set_ylabel("Highest water of the day\n(ft above MHHW)")
    sec = ax.secondary_yaxis("right", functions=(lambda v: v * CM_PER_FT, lambda v: v / CM_PER_FT))
    sec.set_ylabel("cm", color=COLORS["text_2"])
    ax.yaxis.grid(True)
    ax.set_axisbelow(True)
    ax.set_title(f"(a) {NAME}: this season and the coming weeks", fontsize=14, loc="left")
    ax.legend(handles=[Line2D([], [], color=COLORS["el_nino"], lw=2.2, label="Observed"),
                       Line2D([], [], color=COLORS["text_2"], lw=1.1, label="Predicted tide (astronomical)"),
                       Line2D([], [], color=COLORS["el_nino"], lw=1.8, ls=(0, (4, 3)),
                              label=f"Predicted tide raised by the past 30 days' extra height ({extra:+.2f} ft)"),
                       Line2D([], [], color=COLORS["text"], lw=1.2,
                              label=f"NOAA minor flooding level ({thr:.2f} ft above MHHW)")],
              loc="lower left", bbox_to_anchor=(0.0, 1.08), ncol=2, fontsize=11, frameon=False,
              labelcolor=COLORS["text_2"])

    bars = bx.bar(flood.index, flood.values, width=0.8, lw=0,
                  color=[cols.get(cats[y], COLORS["neutral"]) for y in flood.index])
    if now_season in flood.index:
        b = bars[list(flood.index).index(now_season)]
        b.set_facecolor("none")
        b.set_edgecolor(cols.get(cats[now_season], COLORS["el_nino"]))
        b.set_hatch("////")
        bx.annotate(f"{now_season - 1}/{now_season}\nto {last:%-d %b}", (now_season, flood[now_season]),
                    xytext=(0, 4), textcoords="offset points", ha="center", va="bottom", fontsize=10,
                    fontweight="bold", color=COLORS["text"])
    for y in flood.index:
        if cats[y] == "Strong El Niño" and flood[y] > 0 and y != now_season:
            bx.annotate(f"{y - 1}/{y}", (y, flood[y]), xytext=(0, 3), textcoords="offset points", ha="center",
                        va="bottom", fontsize=9.5, color=COLORS["text"])
    bx.plot(gaps, [0.35] * len(gaps), "x", color=COLORS["text_2"], ms=7, mew=1.6, clip_on=False)
    bx.set_xlim(FIRST + 0.3, now_season + 1.2)
    bx.set_ylim(0, max(flood.max(), 1) * 1.18)
    bx.set_ylabel("Days at or above\nthe flooding level")
    bx.yaxis.grid(True)
    bx.set_axisbelow(True)
    bx.set_title(f"(b) {NAME}: days at or above the minor flooding level each season (July–June)", fontsize=14,
                 loc="left")
    bx.legend(handles=[Patch(color=cols[c], label=c.replace("\n", " ")) for c, _, _ in CATEGORIES]
              + [Line2D([], [], marker="x", ls="none", color=COLORS["text_2"], ms=7, mew=1.6,
                        label="Too little data")],
              loc="upper left", ncol=5, fontsize=11, frameon=False, labelcolor=COLORS["text_2"],
              title="ENSO phase of the winter (Dec–Feb RONI)", title_fontsize=11, alignment="left")

    so_far = int(flood.get(now_season, 0))
    ahead = int(((future + extra) >= thr).sum())
    add_note("Not a forecast: the dashed line adds the recent extra height to the tide prediction and leaves out "
             "storms, waves and changes in sea level.")
    add_title(fig, "High tides and minor coastal flooding at San Diego",
              f"Days at or above NOAA's minor flooding level, {now_season - 1}/{now_season} to {last:%-d %B}: {so_far} "
              f"(previous most in a season since {FIRST}/{FIRST + 1}: {most}).")
    add_source(fig, "Data: NOAA CO-OPS (Tides and Currents), San Diego 9410170: verified hourly heights, preliminary "
               "6-minute data for recent weeks (on the hour), tide predictions and NOAA's minor flooding level; "
               "heights above mean higher high water (MHHW). ENSO phase: NOAA CPC RONI.")
    save(fig, args.out,
         alt=f"Two charts for the San Diego tide gauge. Top: the highest water level of each day since "
             f"{a0:%-d %B %Y} and predicted high tides to {a1:%-d %B %Y}, against NOAA's minor flooding level of "
             f"{thr:.2f} ft above MHHW; the water has run {extra:+.2f} ft above the predicted tide over the past 30 "
             f"days, and with that extra height {ahead} of the next {AHEAD} days' high tides would reach the "
             f"flooding level. Bottom: days at or above the flooding level in each July–June season since "
             f"{FIRST}/{FIRST + 1}, coloured by ENSO phase; {so_far} so far in {now_season - 1}/{now_season}.")


if __name__ == "__main__":
    main()
