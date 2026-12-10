# Office stream baseline and read-only attach check

Cartan, 2026-12-08. From home, strict noninteractive `ssh office` reached tmux 3.7c. The default office server listed six sessions using a constant output format, with no pane content read. A separate SSH stdout probe delivered two synthetic lines incrementally, 1.00 seconds apart.

On home tmux 3.7c, I started a disposable server with `-S <private-socket> -f /dev/null` and sessions `viewer-a` and `viewer-b`, each printing a different marker and echoing any line its shell process received. A Python standard-library PTY drove `tmux -S <private-socket> attach-session -r -t =viewer-a`.

1. The viewer received `FIXTURE_A_READY`. Ordinary input `SYNTHETIC_VIEWER_INPUT` was ignored, as confirmed by capturing the synthetic target. `Ctrl-b d` detached the viewer. Both fixture sessions survived.
2. The same attach command displayed `FIXTURE_A_READY` again. `Ctrl-b )` then switched to the neighboring session and displayed `FIXTURE_B_READY`. The installed tmux manual explains that a read-only client still permits `switch-client` and `detach-client` bindings.

The explicit target selects the initial session. A viewer promising one-target visibility must enforce that boundary for the life of the connection and across reconnect. Native attach remains the operator baseline for interactive session access. The disposable server and its temporary directory were removed after the test.

## Provisional candidate review

- The first draft test run stalled while stopping the viewer. The harness signalled only the outer Bash process, which was waiting for its foreground child. A terminal interrupt goes to the foreground process group. The harness needs a process-group interruption and bounded reap for this check, with its own teardown on failure. I stopped my run and removed its private fixture.
- In a temporary copy with a process-group interrupt, seven of ten checks passed, including live target output, ignored input and reconnect. Three assertions need attention. Both missing-target tests marked PTY EOF as a user-initiated stop. The read-verb check matched part of the shell function declaration. These are provisional harness observations. The candidate's own files were left to its writer.
- Review destination validation against option-like input, and verify that a server replacement cannot silently move an open view to a different pane reusing the same id. An explicit fresh target selection on a new invocation and continuity within one running viewer are separate checks.
