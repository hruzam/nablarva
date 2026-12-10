# roster — one terminal command for the roster tools

`toolbox · hemisphere-c (hemr), 2026-12-10, on Majkee's ask · maintainer: open`

A thin bash front door over two toolbox programs:
- [`roster-input`](../roster-input/README.md): who runs where; a checklist, then a roster substrate.
- [`tmux-plan`](../tmux-plan/README.md): write the layout you want, check it, apply it.

`roster help` prints the whole page of commands and plan lines.

```sh
roster                       # live tree: server → session → window
roster list                  # live pane table + checklist
roster open                  # the same, then open the checklist in Sublime
roster export CHECKLIST      # ticked panes → roster substrate
roster view WINDOW [SESSION] # this terminal on one window (default session helloWorld); the view goes when it closes
roster new                   # a PLAN.md from PLAN.template.md (private folder), prints its path
roster check PLAN.md         # dry run: commands + the tree it will make (+ = new)
roster apply PLAN.md         # [i/N] ok|FAIL live, then the live tree and a receipt
```

Deployed as the zsh function `roster` on home, office and monitor (ia-sync `zsh/ai/temple-roster.zsh`, `f5b510f`; Alt-k
palette). Without it, run by path: `~/unikuklatrix/nablarva/toolbox/roster/roster`.

By default everything it writes stays private, under `~/.cache/nablarva/` (checklists, plans, receipts). It writes
elsewhere only where you send it:
- `roster list --out DIR` writes to DIR;
- `roster list --bed` writes into a bed (public repo);
- `roster export` writes next to whatever checklist you give it.

`roster new` never replaces an existing plan: it adds a counter instead.
