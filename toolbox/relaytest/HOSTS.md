# relaytest on another host: make it, then check it

Checked at: code `65ff640` (branch `relay-tests`), on host **home** (x86_64), 2026-12-02 02:41 UTC, with Claude Code
2.1.334 (native install) and Codex 0.172.0 (npm install). This file and its README pointer came in a later commit
that changes no code.
Source: the "ANOTHER HOST" draft by dev-trajectory and dev-cartan, 2026-12-01/02:
`.dev/session/architecture-X2-goal-plan/raw/sandbox-drafted.2026-11-29.md`, lines 93–273 (on home, not in Git).

The host's sandbox login (a second Claude and Codex login in `~/.local/share/nablarva/sandbox-home/`, made on that
host) is Majkee's own procedure and is not in this file. These steps start after it. Go 0 → 6 and stop at the first
step that does not match.

## 0 · Names written into the code

```sh
id -u          # 1000
echo "$HOME"   # /home/hruzam
uname -m       # x86_64 or aarch64
```

If any differs, **stop: that is a dev task, not a setting.** These are written into the code:
- `relaytest/sandbox.py`: six paths and the bwrap line (`--tmpfs /home/hruzam`, `/run/user/1000`);
- `relaytest/verdict.py`: `REQUIRED_INVISIBLE`.

**A different home is the dangerous case.** The sandbox would hide `/home/hruzam` and leave the real home visible,
and T0 would still pass, because it looks for `/home/hruzam/.codex`, `/home/hruzam/.claude` and `/tmp/tmux-1000` by
name.

## 1 · Host programs (fixed paths in the code)

```sh
ls -l /usr/bin/bwrap /usr/bin/tmux /usr/bin/python3
tmux -V                    # 3.7c on home; the T2b key (paste-buffer with a read-only witness) is proven on 3.7c only
python3 --version          # 3.10 or newer (the code's syntax); 3.14.7 on home
/usr/bin/bwrap --ro-bind / / --unshare-user --unshare-pid --proc /proc --dev /dev --tmpfs /home/hruzam /usr/bin/true \
  && echo "bwrap ok"       # user namespaces allowed for your user
cat /sys/kernel/security/lsm   # must list landlock
# from the checkout root (step 4):
python3 -I -c 'import sys; sys.path.insert(0, "toolbox/relaytest"); from relaytest.landlock import abi_version; print(abi_version())'
                           # 6 or more; the tool refuses less. 7 on home
```

## 2 · The two CLIs: their versions drift by themselves

```sh
codex --version; claude --version
readlink -f "$(command -v codex)" "$(command -v claude)"
```

- **Codex** must be the npm install (`…/@openai/codex/bin/codex.js`), or a vendor folder with `bin/codex`,
  `bin/codex-code-mode-host`, `codex-path/rg`, `codex-resources/bwrap` and `codex-package.json`. The tool refuses any
  other layout.
- **Claude** is the native binary in `~/.local/share/claude/versions/`. The tool binds whichever one `claude` points to.
- **No CLI files are copied or staged on the host.** At each run the tool binds, read only, the Codex install's whole
  vendor folder at `/home/hruzam/relaytest-codex-vendor` and the Claude binary at `/home/hruzam/relaytest-bin/claude`.
  Those two paths exist only inside the sandbox. On home the vendor folder is
  `~/.npm-global/lib/node_modules/@openai/codex/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/`.
  On another host, install Codex with npm at the same version, and make sure `codex` and `claude` on the PATH of the
  shell that starts `run.py` are those installs. To see what the tool will bind, from the checkout root:
  `python3 -I -B -c 'import sys; sys.path.insert(0, "toolbox/relaytest"); from relaytest.sandbox import cli_binaries; print(cli_binaries())'`
- **Why each vendor file is needed.** Keep the vendor tree together, read only, at its shipped relative paths:

  ```text
  bin/codex                 the native CLI, including codex queue
  bin/codex-code-mode-host  the Code Mode helper beside the CLI; a lone codex binary loses it
  codex-path/rg             the bundled ripgrep for tool searches
  codex-resources/bwrap     Codex's own Linux sandbox, run inside ours
  codex-package.json        version, target and layout metadata, naming the resource and PATH folders
  ```

  Keep the other shipped resources too. The validator rejects symlinks that escape the tree and special files.
- **Codex's own sandbox runs inside ours** (its `codex-resources/bwrap`): a user namespace inside a user namespace.
  The offline suite does not test this; T1 is the first run that does. Check it first, from the checkout root:

  ```sh
  V=$(python3 -I -B -c 'import sys; sys.path.insert(0, "toolbox/relaytest"); from relaytest.sandbox import cli_binaries; print(cli_binaries()["codex"].parent.parent)')
  /usr/bin/bwrap --ro-bind / / --unshare-user --unshare-pid --proc /proc --dev /dev --tmpfs /home/hruzam \
    --ro-bind "$V" /home/hruzam/relaytest-codex-vendor -- /home/hruzam/relaytest-codex-vendor/codex-resources/bwrap \
    --ro-bind / / --unshare-user --unshare-pid --proc /proc --dev /dev /usr/bin/true && echo "nested bwrap ok"
  ```

- **The host's own `claude` updates itself.** `DISABLE_AUTOUPDATER` in the sandbox login stops only the sandboxed
  copy. On home it went 2.1.332 → 2.1.333 → 2.1.334 within two days.
- **The menus T2 and T2b read were seen on Codex 0.172.0 and Claude 2.1.333.** With any other version a run may stop
  having typed nothing. That is safe, but it spends a run. Write both versions down before any witnessed run and
  compare them with the last good row.
- **After an npm Codex update** the same install path may hold another binary, helper, metadata and resources. The
  next run binds that current tree: **the tool commit and its source hash do not pin the installed vendor bytes.**
  Repeat this step (version, resolved vendor folder, the five files, nested bwrap), then step 4. A passed offline suite
  is not proof for the new version: the next witnessed T1 checks the real CLI under Landlock. Check its record shapes
  (below) before relying on its verdict or token count.

## 3 · Inside the test login home: three things beyond making it

```sh
S=~/.local/share/nablarva/sandbox-home
stat -c '%a %U' "$S"                                                      # 700 and you; the tool refuses anything else
jq '.hasCompletedOnboarding, .lastOnboardingVersion' "$S/.claude.json"   # true, and a version
jq '.projects' "$S/.claude.json"                                          # holds "/home/hruzam/relaytest-home/work": trusted
```

- **Onboarding.** If it is not `true`, start Claude once on the sandbox login (Majkee's launcher, not in this repo),
  choose the theme, and quit. The first Claude T2b run (2026-12-01) stopped on the theme screen.
- **Folder trust, by hand, with no Claude running on this login.** Add at top level:
  `"projects": {"/home/hruzam/relaytest-home/work": {"hasTrustDialogAccepted": true}}`.
  That is the work folder as Claude sees it inside the sandbox, so accepting trust from outside would trust the wrong
  path.
- **Codex needs nothing more.** The tool passes its trust and approval settings at each launch.
- **One login per host, made on that host.** Never copy a sandbox login between hosts: that copies its credentials
  file.

## 4 · The code at one commit, then its offline check

```sh
git -C ~/unikuklatrix/nablarva fetch
git -C ~/unikuklatrix/nablarva worktree add --detach ../nablarva.wt/relay-run <commit>   # clean, detached
cd ~/unikuklatrix/nablarva.wt/relay-run/toolbox/relaytest
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests       # 377 OK at 65ff640 on home
```

The suite checks part of the host: `tests/test_t2b_witness.py` starts a real private tmux server with bwrap and a
real read-only witness. It checks the synthetic menu and key path, not the installed CLIs or their full live sandbox
path.

## 5 · The first live run on that host: T0 (no model tokens, one of the 20)

```sh
cd ~/unikuklatrix/nablarva.wt/relay-run   # the checkout root
python3 toolbox/relaytest/run.py --live T0 --runs-md /absolute/path/to/your/bed/runs.md
```

A pass needs `real_home_invisible`, `tmux_unset` and `cleanup` all `pass`. What the tool does not do yet:
- **A runs.md row does not name its host.** The tool accepts any passing T0 row in runs.md, so a T0 from home would
  let T1 start on the other host. Run T0 on each host, and check by hand that the T0 row came from this host.
- **The 20-a-day cap is counted per host**, in `~/.local/share/nablarva/relaytest/runs/live-runs.ledger`. Two hosts
  can spend 20 each on the same subscription. Agree a split before both run.
- **`tool_source_sha256` covers every file in this folder**, the README and this file included. A commit that changes
  only these docs still gives a new hash, so a T0 matched by commit and hash must come from the same commit.

## 6 · Then the witnessed runs, as on home

T1 → T2 → T2b (Codex, then Claude), each by the group's RUNBOOK witness rule. Raw run folders stay in the private runs
tree (`~/.local/share/nablarva/relaytest/runs/`), outside Git, on that host.

**The shared login: one live run at a time, by agreement.** T1, T2 and T2b mount the one sandbox login whole. The
daily cap's lock covers only its reservation, not the run's lifetime, so it does not serialize runs. The other rules
for groups (shared cap, T0, witness, private evidence) are in the README, "Using isolated test runs from another
group".

## T1 records and tokens across Codex versions

- The supervisor finds a fresh `sessions/**/rollout-*.jsonl` under the sandbox `CODEX_HOME` that matches
  `session_meta`'s work folder and UUID. It copies only that run's record into the private evidence
  (`home/.codex/sessions/`); it never copies a login tree.
- The tolerant reader keeps unknown events and flags malformed or unfinished lines. The attribution and verdict
  selectors are narrower: `verdict.T1_EVENTS` was checked on 0.172.0 (`session_meta`, role-aware
  `response_item/message`, `event_msg/task_complete`, Code Mode `custom_tool_call`). The 0.166 synthetic and 0.167
  native fixtures are shape checks, not full T1 proofs for those versions.
- Tokens come from the **last cumulative** `event_msg/token_count` → `payload.info.total_token_usage` in exactly one
  token-bearing rollout file; totals are not added. With no recognised total, or more than one token-bearing file, the
  total is `unknown`, not zero. The top-level `token_usage_record` is not read.
- **The token reader can undercount.** In one T2 run it read an earlier counter (38,519) while the total at the
  freeze was 58,087 (relay-X3-tests correction C1).
- A new record shape needs a scrubbed fixture and a reviewed reader or selector change. A Codex version number alone
  does not establish compatibility.

## Known gaps (not built)

These are carried in the relay line ledger (`.dev/session/relay-X.ledger.md`, the item "Carried out of
relay-X3-tests").

1. **User, home and uid as one setting,** with T0 checking the real `$HOME` rather than a fixed name.
2. **The host in each summary and runs.md row,** and the T0 rule matching it. This is in addition to matching the T0's
   source hash and CLI versions, not part of it.
3. **One read-only preflight for steps 0–3** that prints pass or fail per line. It is broader than a check of Claude's
   onboarding alone.
4. **A daily cap shared across hosts,** or a fixed share per host.
