# Bounded shell diagnostic — author assignment

Owner: native implementer child, supervised by Cartan. STATUS pen: Cartan only.
Development worktree: `/home/hruzam/unikuklatrix/nablarva.wt/sublime-ide-X0-dev`, detached at `652d1fb3f87e70d74d56d1040c1b01254b98c5d5`.
Own ONLY `/home/hruzam/unikuklatrix/nablarva.wt/sublime-ide-X0-dev/probes/sublime_shell_probe.py`. You are not alone in this codebase;
preserve others’ work and do not revert/stage/commit/push or touch the shared checkout.

Create one small Python-standard-library CLI helper taking `--output /absolute/result.json`.
Do not execute the runtime probe yourself; AST-parse/syntax-check without bytecode writes.
Root will run an exploratory diagnostic, not a qualified/independently witnessed run.

The helper must create a unique owned temporary fixture directory, mode0700, with its own
tmux socket and synthetic ZDOTDIR/HOME, no real user config/login/agent/GUI. Use explicit
absolute tmux/zsh binaries and controlled nonsecret environment for the shell.
Start a dedicated detached tmux session, one pane, interactive zsh with global rc disabled
where possible. Synthetic .zshrc defines one fixed-output custom function and one simple
programmable completion returning one fixed token; disable history writes.

Pre-sealed expectations:
1. A noninteractive zsh using the synthetic directory does not load .zshrc and cannot find
   the custom function; this negative control must actually fail the availability check.
2. Interactive pane loads the fixture; the custom function returns exactly `ide-fixture-ok`.
3. Programmable completion expands `ex<Tab>` to `example-value`, then the function receives
   exactly that argument. Capture result through a fixture file, not transcript matching.
4. stty rows/cols are24/80,36/120,24/80 after explicit tmux resize. Shell pid/cwd persist.
5. The private server is shut down via its exact socket in finally; verify that owned server
   is gone. Never signal unrelated PIDs; no default tmux access or broad kill.

Bound each command/wait. Retain synthetic output and structured command/outcome evidence in
the result JSON even on failure. stdout should print only a compact summary and evidence path.
Record executable versions, helper SHA, fixture root/socket, server identity, expected/observed
values, all verification-relevant commands/results, failures and cleanup. Avoid credentials and
actual environment dumps. A first diagnostic may remain fail/partial; do not hide failures.

No infrastructure framework, arbitrary command dispatch or automated sending to a living agent.
Return code path, syntax outcome, file SHA, assumptions and unresolved issues to Cartan.
