# tvse_tk2td2pl

Personal automation scripts, run by crontab. They discover new TV episodes,
download torrent files into a transmission watch-dir, and organize completed
downloads into a Plex library.

## Layout

- `bin/tvsea-*.py` — per-site collector variants. The suffix identifies the
  target site (e.g. `cnes`, `lcnes`, `tcnes`); `-proxy`, `-max`, `-bom` are
  further variants of the same collector.
- `bin/vpn_*.sh` — run a collector through a VPN.
- `bin/hwaccelenc.sh`, `bin/ktvshowhdenc*.sh` — encoding helpers.
- `bin/correct_mov_filename.py` — unfinished; filename correction is TODO.
- `episodes.yaml`, `install.sh`, `tvse.config` — currently empty placeholders.

## Runtime state (not in this repo)

Collectors expect `~/.tvsea/` to exist with:

- `seriesdef/*.def.yaml` — per-series definitions: keywords, episode id type
  (`date` or `number`), Plex season root, resolution/release-group priority.
- `feedlib/*.json` — cached board listings per category.
- `queue/*.queue.json` — download history per series/season; used to avoid
  re-downloading and to find the last episode id.
- `log/` — per-script log files.

## Conventions

- Scripts run unattended from crontab. Do not rely on stdout or interactive
  input; log to the script's log file instead.
- When a site changes its address or markup, fix the existing variant for
  that site rather than adding another copy. Only add a new variant for a
  genuinely new site.
- Keep the random sleep/backoff behavior in collectors; it exists to avoid
  hammering the source sites.
- Episode matching is keyword-based against board titles. Preserve the
  date/number episode-id logic and the priority selection
  (resolution + release group) when editing discovery code.
- Plex naming: `{series_title}/Season XX/{series_title} - sXXeYY.ext`.

## Git

- Work on a branch and open a PR; do not push directly to `master`.
- Commit messages: short summary line, English or Korean both fine.
