# A copy for safekeeping. Do not run from here.

These files are an exact copy of `~/.cache/nablarva/session-window/`, taken 2026-12-02 by lead.seswin, because a cache
wipe would lose the only copy (relay-X3-tests audit2, orphan G6; docs/test-places.md, "Not decided"). Refreshed
2026-12-07 by trajectory for s17 (kit v2: hooks, pane options, owned state, relay pane, notice, layout and teardown).

- **The scripts run from the cache folder, not from here.** That is the copy the assay checked
  (`_bus/09.assay-start-script.return.md`, attempt 2, for the v1 files) and the path on sheet 1. Every script names the
  cache folder by its absolute path, so run from here it would still read and write the cache folder; `.gitignore` here
  keeps `raw/`, `state/` and `sample-*/` out of Git in case one is made beside them.
- **Drift check, read-only:** `cd ~/.cache/nablarva/session-window && sha256sum -c /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X1-surface/res/sample-scripts/SHA256SUMS`.
  A mismatch means the cache changed after this copy; the lead checks it before each start.
- **Restore** after a wipe: copy these files back into the cache folder and make the `.sh` files executable.
- Their lasting home (this bed, `toolbox/`, or elsewhere) is Majkee's word; this copy does not decide it.
