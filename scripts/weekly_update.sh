#!/bin/zsh
# Weekly automatic update of the SCIL-ENSO site, run by cron (see `crontab -l`):
# re-download NOAA data, rebuild every figure and page, and publish to GitHub Pages.
# Publishes only if every figure built; otherwise nothing is pushed and a notification says so.
# Note: hand-written takeaways and outlook wording in site_config.py are NOT updated by this job.
# Log: logs/weekly_update.log

export PATH=/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin
REPO=/Users/dylanhahn/Projects/enso_viz
PY=/opt/homebrew/Caskroom/miniforge/base/envs/enso/bin/python
LOCK=/tmp/scil_enso_update.lock

cd "$REPO" || exit 1
mkdir -p logs
exec >>logs/weekly_update.log 2>&1
echo "\n===== $(date '+%Y-%m-%d %H:%M') weekly update ====="

notify() { osascript -e "display notification \"$1\" with title \"SCIL-ENSO weekly update\"" >/dev/null 2>&1; }
fail() { echo "STOPPED: $1"; notify "Not published: $1. See logs/weekly_update.log"; rm -rf "$LOCK"; exit 1; }

mkdir "$LOCK" 2>/dev/null || { echo "Another update is running; skipped."; exit 0; }

# never publish half-finished work: stop if anything is uncommitted
[ -z "$(git status --porcelain)" ] || fail "there are uncommitted changes in the project"
git pull -q --ff-only origin main || fail "could not pull from GitHub"

"$PY" update_site.py --refresh || fail "some figures failed to build"

git add docs
if git diff --cached --quiet; then
  echo "No changes to publish."; notify "Ran; nothing new to publish."; rm -rf "$LOCK"; exit 0
fi
git -c user.name=DylHahn -c user.email=156046128+DylHahn@users.noreply.github.com \
  commit -qm "Weekly update $(date +%Y-%m-%d): refreshed NOAA data" || fail "commit failed"
git push -q origin main || fail "push to GitHub failed"
echo "Published $(git rev-parse --short HEAD)."
notify "Published the weekly update."
rm -rf "$LOCK"
