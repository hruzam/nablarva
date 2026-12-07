---
kind: candidate convention
status: for Majkee's review under eSharp POINT e14
by: astrobley, commissioned by seniorDev
checked: 2026-12-01, home-host source documents only
scope: nablarva project terms with explicit host bindings
review_owner: eSharp manager
proposed_home: docs/test-places.md
---

# Test resources and how to find them

Use the descriptive resource name and its exact binding when assigning work. The four classes compose. An isolated test run uses a run worktree and, for authenticated tests, the test login home. The tmux test server supports separate interactive comparisons. Existing socket, session, folder and launcher names are lookup values throughout this candidate.

| Class | Name and one-line definition | Current binding on home | Starts and login | Cost |
|---|---|---|---|---|
| A | **tmux test server** — a standing, separate tmux server for interactive test samples and display comparisons. | `tmux -L sandbox-server`; group 1 session `sandbox`, windows `codex-sample`, `claude-sample`, `session`; group 2 session `sandbox-terwor`, window `terminal`. | Majkee made the server and starts the reviewed sample scripts after the owning group's release. Group actions follow that release. Samples use his ordinary CLI home and subscription login. | CLI turns spend his subscription and can update his ordinary CLI state. Server processes use host resources. |
| B | **isolated test run** — one bounded relaytest execution inside bubblewrap and Landlock with its own private tmux socket. | Launcher `toolbox/relaytest/run.py`, currently on branch `relay-tests`; per-run socket `<run>/tmux.sock`. | The owning head launches under its group's RUNBOOK and Majkee's witness rule. T0 gets a blank home. T1, T2 and T2b mount the test login home whole. | Shared host allowance of 20 live runs per UTC day, including token-free T0. Authenticated turns spend his subscription. |
| C | **test login home** — persistent CLI authentication and state for tests using separate logins to Majkee's existing subscriptions. | `~/.local/share/nablarva/sandbox-home/`; operator launcher `sbx`. | Majkee maintains the logins and uses `sbx` for setup or first-run maintenance. The isolated-run launcher mounts this folder for authenticated tests. | Storage, persistent histories and databases. CLI turns use the same subscriptions. |
| D | **development worktree** — a Git checkout owned for edits to a task's test code. | `~/unikuklatrix/nablarva.wt/relay-tests`, branch `relay-tests`, owned by relay-X3-tests. | The owning head arranges the checkout and assigns edits. A checkout itself selects no CLI login. | Disk and shared Git repository metadata. Commands run from it have their own costs. |
| D | **run worktree** — a clean, detached Git checkout pinned by its owning head for witnessed runs. | `~/unikuklatrix/nablarva.wt/relay-run`, owned exclusively by relay-X3-tests. Another group uses its own path. | The owning head selects and verifies the commit before running. The launcher selects the test login home. | Disk and shared Git metadata. Runs spend the allowance and subscription described in B. |

The short form `dev worktree` is acceptable after the full term. The setup record `architecture-X2-goal-plan/raw/sandbox-drafted.2026-11-29.md` describes the **test login home**. Chapter 6 of `eSharp/roster-proposal.eSharp.md` describes the **tmux test server**. Both paths are under `.dev/session/`.

For A, tmux separates the server's panes and options. Processes retain host access through the ordinary login. For B, the documented containment hides Majkee's real home and tmux and scopes abstract Unix sockets and signals. TCP uses the host network namespace. The shared login home carries history, databases and account-related state across authenticated runs. Approval for a bounded test must account for these limits. [Launcher contract](/home/hruzam/unikuklatrix/nablarva.wt/relay-tests/toolbox/relaytest/README.md:64), [persistent-state proposal](/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X3-tests/raw/proposal.sandbox-home.head.2026-12-01.md:13).

## Read first and invocation shapes

All command shapes below are documentation. The owning task's current release and target checks govern execution.

| Resource | First source and calling form |
|---|---|
| tmux test server | Read [group 1 RUNBOOK](/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X1-surface/RUNBOOK.md:56) and `/home/hruzam/.cache/nablarva/session-window/README.md`. That README names the operator-run `start-claude-sample.sh [baseline\|multiline]` and `start-codex-sample.sh [nohooks\|plain]` scripts and their pane checks. Address shape is `tmux -L sandbox-server <operation> -t <verified-target>` with the owning session matched exactly. Re-read scripts and targets before use. |
| isolated test run | Read [relaytest README, Using the sandbox from another group](/home/hruzam/unikuklatrix/nablarva.wt/relay-tests/toolbox/relaytest/README.md:246), then the owning group's RUNBOOK and `runs.md`. From that group's verified run worktree the T0 shape is `python3 toolbox/relaytest/run.py --live T0 --runs-md /absolute/path/to/owning/bed/runs.md`. Read the launcher contract for each authenticated test and its witness requirement. |
| test login home | Read [setup record](/home/hruzam/unikuklatrix/nablarva/.dev/session/architecture-X2-goal-plan/raw/sandbox-drafted.2026-11-29.md) and [BRIEF 50, second logins](/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X3-tests/_bus/50.head.brief.sandbox.md:13). `sbx <CLI command>` is Majkee's operator setup/maintenance route. It selects the test login home through `HOME` and `CODEX_HOME`. Automated tests use the isolated-run launcher. |
| development worktree | Read the owning bed's STATUS and assigned file ownership, then `toolbox/relaytest/README.md` in its code checkout. The current relay development path is given in D above. |
| run worktree | Read [RETURN 50, answer 4](/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X3-tests/_bus/50.eSharp.return.md:50). Its creation shape is `git worktree add --detach <own-group-path> <named-commit>`. The owning head records the chosen revision, cleanliness and matching T0 evidence. |

## Rules and provenance

1. **Keep run authority with the owning group.** A resource name or a prior successful run provides information for planning. Follow Majkee's release and witness rule in the group's RUNBOOK, with that group's own absolute `runs.md`. The manager has no independent live-run release, including T0. [RETURN 50, answer 1](/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X3-tests/_bus/50.eSharp.return.md:28).
2. **Scope ordinary-login testing to reviewed samples.** For group 1's installed-status-line comparison, Majkee starts its prepared scripts using his ordinary home. The current group 1 release remains proposed in the cited RUNBOOK. Standing working seats stay on the usual tmux server. Disposable samples may occupy the test server or an isolated run according to their task. [Group 1 RUNBOOK](/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X1-surface/RUNBOOK.md:52).
3. **Name and verify the tmux server and target before mutation.** On the shared test server, change only the released group's session and window options. Pane IDs can repeat on another server. Server-wide changes require their own scope because both groups share this server. Teardown follows named test sessions and samples. [Group 1 RUNBOOK](/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X1-surface/RUNBOOK.md:56).
4. **Use the test login home through the correct route.** Majkee may perform `sbx` setup outside a test run. Scripted authenticated tests use the isolated-run launcher. Account connectors stay signed out; BRIEF 50 forbids signing into them inside `sbx`. Login and configuration maintenance remain with Majkee. Histories and databases currently persist. Cleanup requires his word, and R1–R5 cleanup changes remain proposed. [BRIEF 50](/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X3-tests/_bus/50.head.brief.sandbox.md:24), [cleanup proposal](/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X3-tests/raw/proposal.sandbox-home.head.2026-12-01.md:29).
5. **Keep development and witnessed code distinct in the relaytest workflow.** Edit the assigned development worktree. Run from the owning group's clean detached worktree at its named commit, with the full source hash checked against a passed T0 until Q1 implements that check. Each head controls its own run checkout. [RETURN 50, answer 4](/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X3-tests/_bus/50.eSharp.return.md:50), [README](/home/hruzam/unikuklatrix/nablarva.wt/relay-tests/toolbox/relaytest/README.md:253).
6. **Coordinate the shared live-run slot with Majkee under the current procedure.** One live run runs at a time on this host. Q9's lock is parked. The head's interim answer asks Majkee before a run. A merge of `relay-tests` into core and making Q9 a prerequisite for another group are pending proposals requiring resolution. The cited operational answer permits each group's own detached checkout. [RETURN 50, answers 2 and 4](/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X3-tests/_bus/50.eSharp.return.md:31), [Q9](/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X3-tests/queue.md:17).
7. **Choose the isolated-run route for proposed unattended or unfamiliar test agents.** This is a candidate planning rule scoped to bounded tests the launcher supports. Assess the actual home, network and persistent-state exposure in the owning task before release. It extends no general assurance to arbitrary untrusted agents. [Houston constraint 3](/home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/_bus/14.houston.consult.md:23).
8. **Keep private evidence in the designated private run or scratch tree.** Raw captures, transcripts, status input, login material and actual run secrets stay outside Git. A group's ledger records cleaned findings and evidence pointers. [README](/home/hruzam/unikuklatrix/nablarva.wt/relay-tests/toolbox/relaytest/README.md:264), [group 1 RUNBOOK](/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X1-surface/RUNBOOK.md:77).

## Discovery, keeper and handover

Current discovery is the manager's POINT e14 → this candidate and the [Houston consult](/home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/_bus/14.houston.consult.md). The eSharp manager owns the candidate through review and carries outstanding questions to the relevant head or Majkee.

Proposed durable discovery after promotion is `AGENTS.md → docs/test-places.md → resource contract → owning bed's STATUS/RUNBOOK`. The saddle needs one link under task-needed substrate. The page carries definitions and a small dated host-binding table, and routes command detail to the resource contract. Host paths, logins, allowances and witness rules are established for home only here. Another host needs its own evidenced bindings before use. This page's project scope leaves global `.germline` behavior to its existing contracts.

Proposed durable keeper is the project head assigned maintenance of shared test resources, initially nominated as the eSharp manager. At promotion, record the confirmed role and the keeper's acceptance. Before that keeper retires, hand ownership to an accepting successor. Resource upkeep remains with its owning head and Majkee for login custody. A handover records the accepting keeper, the durable page and each resource owner/contract, plus unresolved questions in the receiving task's doing-state. Before retiring this temporary eSharp file, the manager checks the saddle link, every contract pointer and the durable keeper's acceptance. This follows flag L16.9–12 and Houston constraints 1–2. The promotion and links described here await review.

## Naming sweep recorded before candidate creation

On 2026-12-01, `core` at `d7f2241`, searched 2,791 current text files selected by `rg --files --hidden`. Selection excluded `.git`, `.majkee` and `.hlm` at every depth, `CACHE*`, `majkee-personal-notes.md`, `*.jsonl`, `*.log`, `*transcript*`, `*capture*`, `secrets*`, and this candidate. Allowed extensions were `.md`, `.py`, `.sh`, `.zsh`, `.toml`, `.yaml`, `.yml`, `.json`, `.conf`, `.txt`. Each selected file was searched with `rg -n -i -F -- '<term>' <selected-files>`. Counts below are matching lines. Existing untracked consultation text was included. This is a project text sweep with declared exclusions.

| Term | Lines | Hits and disposition |
|---|---:|---|
| `tmux test server` | 2 | `_bus/14.houston.consult.md`, lines 15 and 23. Both are this naming consultation. |
| `isolated test run` | 1 | Same consult, line 23. |
| `test login home` | 1 | Same consult, line 23. |
| `development worktree` | 1 | Same consult, line 23. |
| `run worktree` | 3 | Same consult, line 23; `proposal.test-places.manager.2026-12-01.md`, lines 33 and 46. Consultation and proposal only. |
| `dev worktree` | 1 | Proposal, line 33. Acceptable short form after definition. |
| `docs/test-places.md` | 1 | Consult, line 19. Proposed page absent at this check. |
| `sandbox-server` | 38 | Existing binding, including `session-window-X1-surface/RUNBOOK.md:56`, `eSharp/eSharp.decisions.majkee.2026-11-22.md:360`. |
| `sandbox-home` | 52 | Existing login-home binding, including `relay-X3-tests/RUNBOOK.md:45`, `relay-X3-tests/raw/proposal.sandbox-home.head.2026-12-01.md:8`. |
| `sbx` | 29 | Operator launcher, including `relay-X3-tests/_bus/50.head.brief.sandbox.md:18–20` and the setup record. |
| `bench` | 404 | Substring hits include existing session-console workbenches (`apps/session-console/README.md:4,17,21`) and benchmark material. This reinforces the descriptive name for A. |

The descriptive full names currently have no competing operational definition in the searched project text. Existing worktree paths still require their owning bed to disambiguate them. Source-only inspection confirms the launcher contract on the separate `relay-tests` branch. No tmux operation or live run formed part of this review.

## Draft team notice for the manager to send after review

```text
[test places] Read the convention page named in this notice before planning a test.
Candidate currently at .dev/session/eSharp/candidate.test-places.convention.md.
tmux test server = standing sandbox-server for reviewed interactive samples.
isolated test run = one bounded relaytest launch with a private socket.
test login home = persistent sandbox-home state for the same subscriptions.
development worktree = assigned edits; run worktree = own clean pinned checkout.
Use the owning group's RUNBOOK, release, ledger and witness rule.
Coordinate the shared live slot with Majkee while Q9 remains parked.
Read the linked contracts for commands, state exposure and host bindings.
The eSharp manager carries review questions and the keeper handover.
```
