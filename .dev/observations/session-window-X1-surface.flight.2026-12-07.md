---
kind: session-process record — what session-window-X1-surface taught about running sessions (append-only, never pruned)
by: lead.seswin (flight · claude-opus-5-5) · 2026-12-07 · home
bed: .dev/session/session-window-X1-surface/ (gate met: GO, 2026-12-07; not pruned — eSharp decisions, section 20)
---

# What worked

- **A decision sitting by phone, by voice.** One question at a time, a one-line read-back of what was heard, his words
  kept verbatim in a decision file with the lead's reading kept apart. Voice noise was caught by the read-back, not by
  guessing: "pen" was pane, "Tmax" was tmux, "sign 61" was `%61`. He answered the whole sheet that way.
- **"No ceremony" turned into a standing developer loop.** After he said bureaucracy has his instant yes, the release
  became one word for every iteration (test → reconcile or research → release again), and the starts and trust dialogs
  moved to the lead. His hands are needed only for architectural calls or a witness only he can give. The sheet
  shrank from five themes to three questions.
- **Buddy, witness and real audit as three separate reads.** The Codex buddy's opposition corrected the design (owned
  state, not inferred) and a factual hope of the lead's (OSC 7501 does not reach tmux 3.7c). The witness, judging the
  raw evidence before reading the account, caught the account where it said more than the evidence (timing of a key, the
  origin of a 120-second figure, a check whose captures preceded the event). The real audit, reading only the public
  record, caught an unsafe rule, lost qualifications, an unmapped outside-scratch inventory and a public account note.
- **A child stopping at an unexpected dialog** kept a shared resource safe: `codex --disable hooks` (0.174.0) offered to
  restart the shared Codex daemon for every Codex seat. Research, not a guess, found the local option and the
  `--no-daemon` flag.

# What went wrong, and the rule it leaves

- **Estimated times written as facts** (STATUS said "since about 08:05" before 08:04). Rule: read the clock or the
  file's mtime; never write a time from memory.
- **A background wait inside a foreground command** (`( … ) &`), untracked; once more in this bed's life. Rule: a wait
  is its own background command, tied to the answer file with a deadline.
- **zsh does not split an unquoted variable into words** (`git add $files` passed one long path). Rule: pass paths as an
  argument list from a program (`-z` and Python), never by word splitting.
- **Endorsing an operator's rule before checking the program that owns it.** The lead called the caret-at-column-0–2 rule
  reliable; pane-look's own checklist rejects it as proof. Rule: read the owning program's checklist before agreeing.
- **Rails in a child's spawn brief bind it for life.** A later message from the lead could not lift "no key into `%0`";
  the child's permission layer refused, correctly. The lead's own typed fix in that pane was refused too, and not worked
  around. Rule: write the rail for the whole task at spawn, and route a refused action back to the operator as a choice.
- **A signal-ended Codex leaves its pane's terminal broken**, and a fix from outside does not hold, because the shell
  restores its saved settings on the next redraw. Rule: start scripts run `stty sane` first.
- **A shared checkout.** Another seat's uncommitted row sat in `pulse.md`; a pathspec commit would have published it. Rule:
  stage only your own change (by blob), commit the index, never a shared file by pathspec. And another seat's push may
  carry your local commits — check what is public before assuming it is still local.
- **A child's public return carried an account-state line from a CLI banner** into a pushed commit. The lead's privacy
  check looked for ids only. Rule: a public return gets a privacy pass for account and personal state too, before it is
  committed — history cannot be cleaned without a force push.

# Kept for the next head

- The witness rule (evidence first, account after) is worth its cost every time.
- A buddy's context runs out: it fell from about 65% to about 30% over the day. Brief it short and let it delegate reads.
- Coordination notices that arrive while the lead is mid-turn can miss the pane (e18, e20); the manager re-pointed them.
