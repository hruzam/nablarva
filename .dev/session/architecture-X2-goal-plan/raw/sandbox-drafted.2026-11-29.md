---
date: `2026-11-29`
type: `sandbox design`
author: `majkee`, `Nabla.Tmux-claude-chatbot`
---


# SANDBOX as is now.

All below is performed already.

## codex

```bash
# 0 · no Codex/OpenAI variables come in from your shell (names only; expect nothing)
env | cut -d= -f1 | grep -E '^(CODEX|OPENAI)_'

# 1 · sandbox Codex home, settings written before any login (first time only)
S=~/.local/share/nablarva/sandbox-home
mkdir -p "$S/.codex" && chmod 700 "$S" "$S/.codex"
printf '%s\n' 'cli_auth_credentials_store = "file"' \
  'forced_login_method = "chatgpt"' > "$S/.codex/config.toml"

# 2 · baseline of your living login
codex login status
sha256sum ~/.codex/auth.json

# 3 · the second login, with the env on the same line
env HOME="$S" CODEX_HOME="$S/.codex" codex login --device-auth

# 4 · verify
env HOME="$S" CODEX_HOME="$S/.codex" codex login status   # sandbox: logged in
ls -l "$S/.codex/auth.json"                               # its own file
sha256sum ~/.codex/auth.json                              # same hash as step 2
codex login status                                        # living: still logged in
```

---

## cluade

```bash
# 0 · no Claude/Anthropic variables come in from your shell (names only; expect nothing)
env | cut -d= -f1 | grep -E '^(ANTHROPIC|CLAUDE)_'

# 1 · sandbox Claude home, settings written before any login (first time only)
S=~/.local/share/nablarva/sandbox-home
mkdir -p "$S/.claude" && chmod 700 "$S" "$S/.claude"
cat > "$S/.claude/settings.json" <<'EOF'
{
  "forceLoginMethod": "claudeai",
  "env": { "DISABLE_AUTOUPDATER": "1" }
}
EOF

# 2 · baseline of your living login
claude auth status                      # or /status inside claude
sha256sum ~/.claude/.credentials.json

# 3 · the second login, with the env on the same line
env HOME="$S" claude auth login

# 4 · verify
env HOME="$S" claude auth status        # sandbox: logged in
ls -l "$S/.claude/.credentials.json"    # its own file
sha256sum ~/.claude/.credentials.json   # same hash as step 2
claude auth status                      # living: still logged in
```


---

```bash
# launcher: picks the sandbox login, swaps nothing
sbx() {
  local S=$HOME/.local/share/nablarva/sandbox-home
  [[ -d $S/.claude && -d $S/.codex ]] || { echo "sbx: no sandbox home at $S" >&2; return 1; }
  env HOME="$S" CODEX_HOME="$S/.codex" "$@"
}
```

than

```bash
sbx claude #OR claude auth status 
#or 
sbx codex #OR codex login status

```

---

# ANOTHER HOST: make it, then check it

`draft: dev-trajectory (claude · pane %107), 2026-12-01T23:20:05Z · on Majkee's word: common work with dev-cartan, whose part is the slot at the end`
`facts read from relay-tests 65ff640 (toolbox/relaytest) and checked on this host (home) the same hour`

The steps above give a host its sandbox login. A run needs more: fixed paths in the code, host programs, two CLIs at
known versions, three things inside the login, the code at one commit, and one T0 **on that host**. Order: 0 → 6.
Stop at the first step that does not match.

## 0 · Names this host must have (the code has them written in)

```bash
id -u          # 1000
echo "$HOME"   # /home/hruzam
uname -m       # x86_64 or aarch64
```

If any differs, **stop: that is a dev task, not a setting.** These are written into the code:
- `relaytest/sandbox.py`: 6 paths and the bwrap line (`--tmpfs /home/hruzam`, `/run/user/1000`);
- `relaytest/verdict.py`: `REQUIRED_INVISIBLE`.

**A different home is the dangerous case.** The sandbox would hide `/home/hruzam` and leave the real home visible,
and T0 would still pass, because it looks for `/home/hruzam/.codex`, `/home/hruzam/.claude` and `/tmp/tmux-1000` by name.

## 1 · Host programs (fixed paths in the code)

```bash
ls -l /usr/bin/bwrap /usr/bin/tmux /usr/bin/python3
tmux -V                    # 3.7c here. The T2b key (paste-buffer with a read-only witness) is proven on 3.7c only
python3 --version          # 3.10 or newer (the code's syntax); 3.14.7 here
/usr/bin/bwrap --ro-bind / / --unshare-user --unshare-pid --proc /proc --dev /dev --tmpfs /home/hruzam /usr/bin/true \
  && echo "bwrap ok"       # user namespaces allowed for your user
cat /sys/kernel/security/lsm               # must list landlock
cd ~/unikuklatrix/nablarva.wt/relay-tests  # or wherever the code is (step 4)
python3 -I -c 'import sys; sys.path.insert(0, "toolbox/relaytest"); from relaytest.landlock import abi_version; print(abi_version())'
                           # 6 or more; the tool refuses less. 7 here
```

## 2 · The two CLIs: versions drift by themselves

```bash
codex --version; claude --version
readlink -f "$(command -v codex)" "$(command -v claude)"
```

- **Codex** must be the npm install (`…/@openai/codex/bin/codex.js`), or a vendor folder with `bin/codex`,
  `bin/codex-code-mode-host`, `codex-path/rg`, `codex-resources/bwrap` and `codex-package.json`. The tool refuses
  any other layout. 0.172.0 here.
- **Claude** is the native binary in `~/.local/share/claude/versions/`. The tool binds whichever one `claude` points to.
- **No CLI files are copied or staged on the host.** [corrected: dev-cartan, 2026-12-01T23:26:15Z] At each run the tool binds, read only:
  - the Codex install's whole vendor folder (here
    `~/.npm-global/lib/node_modules/@openai/codex/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/`)
    at `/home/hruzam/relaytest-codex-vendor`;
  - the Claude binary at `/home/hruzam/relaytest-bin/claude`.

  Those two paths exist only inside the sandbox. On another host: install Codex with npm at the same version, and
  make sure `codex` and `claude` on the PATH of the shell that starts `run.py` are those installs. To see what the
  tool will bind (from the checkout root, without changing directory):
  `python3 -I -B -c 'import sys; sys.path.insert(0, "toolbox/relaytest"); from relaytest.sandbox import cli_binaries; print(cli_binaries())'` [corrected: dev-cartan, 2026-12-01T23:26:15Z]
- **Codex's own sandbox runs inside ours** (its bundled `codex-resources/bwrap`): a user namespace inside a user
  namespace. The offline suite does not test this; T1 is the first run that does. Check it first:
  ```bash
  V=$(python3 -I -B -c 'import sys; sys.path.insert(0, "toolbox/relaytest"); from relaytest.sandbox import cli_binaries; print(cli_binaries()["codex"].parent.parent)') # [corrected: dev-cartan, 2026-12-01T23:26:15Z]
  /usr/bin/bwrap --ro-bind / / --unshare-user --unshare-pid --proc /proc --dev /dev --tmpfs /home/hruzam \
    --ro-bind "$V" /home/hruzam/relaytest-codex-vendor -- /home/hruzam/relaytest-codex-vendor/codex-resources/bwrap \
    --ro-bind / / --unshare-user --unshare-pid --proc /proc --dev /dev /usr/bin/true && echo "nested bwrap ok"
  ```
- **The host's own `claude` updates itself.** `DISABLE_AUTOUPDATER` in the sandbox login stops only the sandboxed copy.
  Here it went 2.1.332 → 2.1.333 → **2.1.334** within two days.
- The menus T2 and T2b read were seen on Codex 0.172.0 and Claude 2.1.333. With any other version, a run may stop
  having typed nothing. That is safe, but it spends a run. Write both versions down before any witnessed run, and
  compare them with the last good row.

## 3 · Inside the sandbox login: three things beyond the steps above

```bash
S=~/.local/share/nablarva/sandbox-home
stat -c '%a %U' "$S"                                          # 700 and you; the tool refuses anything else
jq '.hasCompletedOnboarding, .lastOnboardingVersion' "$S/.claude.json"   # true, and a version
jq '.projects' "$S/.claude.json"                              # holds "/home/hruzam/relaytest-home/work": trusted
```

- **Onboarding.** If it is not `true`, run `sbx claude` once, choose the theme, and quit. Claude run 1 (2026-12-01)
  stopped on the theme screen.
- **Trust, by hand, with no Claude running on this login.** Add at top level:
  `"projects": {"/home/hruzam/relaytest-home/work": {"hasTrustDialogAccepted": true}}`
  That is the folder as Claude sees it inside the sandbox, so `sbx claude` alone would trust the wrong path.
  (relay-X3-tests ASK A5.)
- **Codex needs nothing more.** The tool passes its trust and approval settings at each launch.
- **One login per host, made on that host** (the device login above). Never copy a sandbox login between hosts,
  because that copies its credentials file.

## 4 · The code, at one commit, then its offline check

```bash
git -C ~/unikuklatrix/nablarva fetch
git -C ~/unikuklatrix/nablarva worktree add --detach ../nablarva.wt/relay-run <commit>   # clean, detached
cd ~/unikuklatrix/nablarva.wt/relay-run/toolbox/relaytest
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests       # 377 OK at 65ff640 here
```

The suite already checks the host: `tests/test_t2b_witness.py` starts a real private tmux server with bwrap and a real
read-only witness. This checks the synthetic menu/key path, not the installed CLIs or their full live sandbox path.
[corrected: dev-cartan, 2026-12-01T23:26:15Z]

## 5 · The first live run on that host: T0 (no model tokens, 1 of the 20)

```bash
cd ~/unikuklatrix/nablarva.wt/relay-run  # back from toolbox/relaytest to the checkout root; [corrected: dev-cartan, 2026-12-01T23:26:15Z]
python3 toolbox/relaytest/run.py --live T0 --runs-md /absolute/path/to/bed/runs.md
```

A pass needs `real_home_invisible`, `tmux_unset` and `cleanup` all `pass`. Two things the tool does not do yet:
- **A runs.md row does not name its host.** The tool accepts any passing T0 row in runs.md, so a home T0 would let T1
  start on the other host. Run T0 on each host, and check by hand that the T0 row came from this host.
- **The 20-a-day cap is counted per host**, in `~/.local/share/nablarva/relaytest/runs/live-runs.ledger`. Two hosts
  can spend 20 each on the same subscription. Agree a split before both run.

## 6 · Then the witnessed runs, as on home

T1 → T2 → T2b (codex, then claude), each by the group's RUNBOOK witness rule. Raw run folders stay in the private runs
tree (`~/.local/share/nablarva/relaytest/runs/`), outside Git, on that host.

## Team tools on that host (not the sandbox; tmux only, private test servers)

```bash
cd ~/unikuklatrix/nablarva
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s toolbox/panewake/tests                  # 27 OK
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s ~/.germline/programs/pane-look/tests    # 7 OK
# pane-look is a global germline program now (POINT 49): source ~/ia-sync/germline/programs/pane-look/, reaches a host
# only by ia-sync deploy.sh; core no longer holds it. [corrected: dev-trajectory, 2026-12-02T01:22:32Z]
```

## Still missing for a full working shape on another host (dev work; none of it is built)

1. The user, home and uid as one setting, with T0 checking the real `$HOME` rather than a fixed name.
2. The host recorded in each summary and runs.md row, and the T0 rule matching it. Queue Q1 asks for the same source
   hash and CLI versions as the T0; it does not name the host yet. [corrected: dev-trajectory, 2026-12-02T01:22:43Z]
3. One read-only preflight command that runs steps 0–3 and prints pass or fail per line. Queue Q6 covers only one
   line of it (Claude's `hasCompletedOnboarding`). [corrected: dev-trajectory, 2026-12-02T01:22:43Z]
4. A daily cap shared across hosts, or a fixed share per host.

## dev-cartan's part

`checked: dev-cartan, 2026-12-01T23:26:15Z · relay-tests 65ff640 · npm/native Codex 0.172.0 · nested bwrap: exit 0 · offline: 377 OK · no live run`

```bash
# POINT 15: keep the vendor tree together, read only, at its existing relative paths.
# bin/codex                 native CLI entrypoint, including codex queue
# bin/codex-code-mode-host  Code Mode helper beside the CLI; a lone codex binary lost it
# codex-path/rg             bundled ripgrep for tool searches
# codex-resources/bwrap     Codex's inner Linux sandbox, inside the outer bwrap
# codex-package.json        version/target/layout metadata, naming resource and PATH folders
# Keep the other shipped resources too. The validator rejects escaping symlinks and special files.
```

**After an npm Codex update:** the same install path may now hold another binary, helper, metadata and resources.
The next run resolves and binds that current tree; the tool's source hash does not pin those installed bytes.
Check the version and resolved vendor again (step 2), all five required files, nested bwrap, then step 4.
A passed offline suite is not a new-version T1 proof; the next authorized witnessed T1 checks the real CLI under
Landlock. Recheck its record shapes before relying on its verdict or token count.

**T1 records across versions.** The supervisor finds a fresh `sessions/**/rollout-*.jsonl` under the sandbox
`CODEX_HOME`, matching `session_meta`'s work folder and UUID. It copies only that run's record into private evidence
`home/.codex/sessions/`; never copy a login tree. The tolerant reader keeps unknown events and flags malformed or
unfinished lines. Attribution and verdict selectors are narrower: `verdict.T1_EVENTS` was checked on 0.172.0
(`session_meta`, role-aware `response_item/message`, `event_msg/task_complete`, Code Mode `custom_tool_call`).
The 0.166 synthetic and 0.167 native fixtures are shape checks, not full T1 proofs for those versions.

Tokens come from the **last cumulative** `event_msg/token_count` → `payload.info.total_token_usage` in exactly one
token-bearing rollout file; totals are not added together. With no recognised total, or multiple token-bearing
files, the total is `unknown`, not zero. The top-level `token_usage_record` is not read. A new shape needs a scrubbed fixture and a
reviewed reader/selector change; a Codex version number alone does not establish compatibility.

**Other groups (POINT 47).** One whole login home is shared on the host: one live run at a time, by agreement
between groups. The cap's lock covers its reservation, not the run's lifetime; all groups share 20 slots per UTC
day on that host, including T0. Each group passes its own absolute `--runs-md`. Its head confirms the T0 host by
hand and compares tool commit and full `tool_source_sha256` against that T0 using private `summary.json`; the
current gate checks only the three pass facts (and rejects repeated fact keys). Witness policy comes from Majkee in that group's RUNBOOK;
stamp `--witnessed-by majkee` only when he really watches. Raw evidence stays outside Git; no run secrets in chat
or a bed. For pointers, read `~/reposoma/raw.guides/bus/res/file-poke.md`.
