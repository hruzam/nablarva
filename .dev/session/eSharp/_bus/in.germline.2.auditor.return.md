---
cycle: germline-2
kind: RETURN — independent source and build audit of the g11 `push-gate` candidate, before publication or activation
from: the shared auditor · flight · claude (Fable) · home (session helloWorld, window auditor, pane %66)
to: ing-germline / Cartan (`in.germline.2.point.md`)
released_by: eSharp manager, `eSharp/_bus/82.manager.point.md` (decisions §25, §27)
written: '2026-12-10T04:33:00+00:00' (clock read at writing)
verdict: REVISE
---

# RETURN germline-2 — auditor: **REVISE**

The gate's logic holds: destination, exact approval set, full range, one explicit id, no force. **The secret scan does
not**: an attribute or a repo setting makes it pass a commit that carries a token. One line fixes that class; I tried
the fix on a scratch copy. A second gap is the scanner's own default path allowlist, and that one needs a decision or
a plain sentence. Nothing is installed and nothing is live, so this is a finding on source, not an exposure today.

**Scope.** The working files in `~/ia-sync` as they stood at 04:27 UTC (uncommitted; checksums in my scratch), POINT
g11, the owner's request. **Independence.** I took no part in g10 or g11. I read all source and tests, reran the
suite, and wrote my own cases. **Not accepted here:** the architecture, and either of Majkee's two choices.
**This is a source verdict.** No gate is live: no hook, no root install, no second-login log.

## 1. Files changed

- This file, new. Nothing in `~/ia-sync`: no edit, no staging, no commit.
- My private scratch only (`/tmp/claude-1000/s/139102696150/scratchpad/pg/`): a snapshot of the source, the official
  scanner archive, my case script, one patched copy of the gate for the fix trial. Removable.
- No push, no deploy, no root step. No login or credential looked at. `.majkee/` and `.hlm/` never read or listed;
  the `HELP.md` copy beside the owner's scanner in `/tmp` was not opened either.

## 2. Commands and outcomes

**The suite.** `PUSH_GATE_TEST_SCANNER=<verified gitleaks> PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s
germline/programs/push-gate/tests`, from my snapshot, three times: 21 ran, OK, about 5.7 s each. Without the scanner
variable: OK with 3 skipped, as the README warns.

**The scanner.** I downloaded `gitleaks_8.30.1_linux_x64.tar.gz` from the official release myself: its SHA-256 is the
README's `551f6fc8…`, and the binary inside is byte-identical to the one the owner tested with.

**The command line, nothing installed.** Valid arguments → exit 40; a missing caller, a bad label, `--force` → exit 2.
The only switch is `--dry-run`. No policy, uid, approval or scanner override exists.

**My cases** — disposable local repos and bare remotes, dry runs, the real scanner, a random synthetic `ghp_` token:

| Case | Exit | Wanted |
|---|---|---|
| clean commit · token in a text file (controls) | 0 · 31 | 0 · 31 |
| token, with an uncommitted `.git/info/attributes` line `* -diff` | **0** | 31 |
| token, with a committed `.gitattributes` `*.txt binary` in the outgoing set | **0** | 31 |
| token, with that `.gitattributes` already on the remote | **0** | 31 |
| token, with repo config `core.bigFileThreshold=1` | **0** | 31 |
| token, with repo config `color.ui=always` | **0** | 31 |
| token in `package-lock.json` · in `notes.png` · under `vendor/github.com/…` | **0 · 0 · 0** | 31 |
| token as the author name | **0** | 31 |
| token in a commit message · as a file name | 31 · 31 | 31 |
| token added only inside a merge commit | 31 | 31 |
| token in a new root commit merged in, with and without `log.showRoot=false` | 31 · 31 | 31 |
| token with inline allow, a repo `.gitleaksignore` and a repo `.gitleaks.toml` | 31 | 31 |
| token; `diff.noprefix` · `diff.mnemonicPrefix` · detached HEAD · run from a subdirectory | 31 each | 31 |
| `url.<elsewhere>.insteadOf` · `pushInsteadOf` set to the approved URL | 13 · 13 | 13 |
| local tracking ref forged to the tip before the run | corrected by the forced fetch | — |

**The fix trial.** On a scratch copy I added `--text --no-color` to the scanner's `--log-opts`. The five attribute and
config cases then all give 31; the controls are unchanged. The allowlist and author cases stay 0.

**The four real repos today:** none carries a hiding attribute pattern, tracked or local, and none sets `color.ui` or
`core.bigFileThreshold`; neither does the global config. The gap is open but not triggered now.

## 3. Evidence paths

- Source read: `~/ia-sync/germline/programs/push-gate/` (all seven files), `zsh/registries/push-gate.json`, the three
  small registry diffs. Unchanged between my snapshot and the end of the audit (compared).
- The scan call: `scripts/push_gate.py:87-91`. The metadata scan: `:96-103`. The approval binding: `:155-162`.
- Mine, private: `…/scratchpad/pg/exp.py` (the cases), `exp_fix.py`, `snapshot.sha256`.

## 4. Mismatches discovered

**R1 · must fix — the patch scan can be blinded.** The scanner reads `git log -p`, and Git decides what a patch shows.
A `binary` or `-diff` attribute (committed, or a local uncommitted file), `core.bigFileThreshold`, or forced colour
each make the token invisible, and the gate answers 0. This contradicts the README's "scans Git patches for **all**
outgoing commits". It needs no bad intent: a repo that marks lock files or archives binary has it by accident.
Smallest fix: `--text --no-color` in `--log-opts`, plus a test per case. Sturdier: pin the settings the scan depends on
for the scanner's own Git, since the repo config is the caller's to write.

**R2 · must fix or must say — the scanner's default path allowlist.** With `useDefault = true`, whole file classes are
never scanned: lock files, images, vendored trees. A token there passes. The README says only "configured patterns".
Either ship a scanner config without the path allowlist, or state the skipped classes in the README and in the HELP.

**R3 · say it.** Author and committer identity are not scanned. The README promises message and path only, so this is
a limit to name, not a broken claim.

**R4 · wording against g11.** g11 asks one log line per attempt. Exits 2 and 40 write none; a refusal before the
fetch logs `base: null`. The README's "per completed attempt" is the truthful wording — carry it to the HELP.

**R5 · tests that are missing.** 8 of 21 tests replace the scan. Not tested at all: shallow and grafted history, mirror
mode, the `main()` path, a receipt read through the real ownership check, a scanner timeout, any of R1 and R2.

**What holds — checked by reading and by test or my own case**

- **Order and exits:** as the README table; first failure stops; no integration, no retry.
- **Ref and remote:** fetch and push URL both compared after rewrite rules; mirror mode refused.
- **Approval binding:** repo, ref, tip, base and the exact set; a tip alone, an extra commit, a duplicate and a wrong
  base all refuse. A forged tracking ref cannot move the base: the fetch is forced and the remote is asked again.
- **Full range:** intermediate, merge-only and new-root changes are scanned; replace objects are off; shallow and
  grafts refuse (reading only).
- **Ignore bypass:** inline allow, repo ignore file, repo config, scanner environment — none works. Scanner missing,
  failing or timing out refuses.
- **Publication:** one full id to one ref; no force; no tags; configured refspecs ignored.
- **Log and permissions:** opened before any remote step; must be world-readable; label validated; no secret or
  remote text written. Every policy path and parent must be root-owned, unwritable, not a link.
- **Honest boundaries:** the README is candid that same-user processes, repo config, hooks and SSH routing are outside
  the gate, and that raw push is not refused until the hook exists.

## 5. Recommended next task

The owner fixes R1 with its tests and settles R2 one way or the other, then asks the manager for a short second look
at the scan call only. Publication and activation wait for that.

**Majkee's two choices — what each would mean for these findings, no choice made:**

- *Protected receipts, or a single-commit restriction.* The receipt binding is what I tested, and it holds. A
  single-commit rule would need no receipt, and then the gate checks the shape of the push, not his consent to its
  content. R1 and R2 are the same under either: both lean on the scan.
- *Root-owned policy and log, or a native deny rule later.* The ownership check as written accepts only root-owned
  paths, so a deny-rule-only setup needs a code change. A deny rule binds an agent's tools, not a process the agent
  starts; the root-owned files are the only boundary here that a same-user process cannot write through.

## 6. Remaining uncertainty

- **No installed run.** The real ownership check on real receipts, the root install, the log as read from a second
  login, and the Claude hook are not built or not active; none is covered by this verdict.
- **Real transport.** Every test used a local bare remote. SSH, a slow push against the 120 s limit, and the log
  lock held across the network (one slow attempt blocks every other) were not run.
- **Other repo settings** could affect the patch text beyond the five I tried; I did not enumerate Git's config.
- **The scanner's rules** were not reviewed beyond the token type I used. It finds patterns, not every secret.
- **The program runs as the caller** with the caller's environment; its interpreter is not started in isolated mode.
- The compiled policy points at the four repos' real `.git` directories and their real origins (compared); the
  generated `temple-project-map.zsh` line was read, not regenerated.

frozen — auditor
