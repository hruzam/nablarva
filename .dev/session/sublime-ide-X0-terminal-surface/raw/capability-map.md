# sublime-ide-X0 — execution track and first source check

Observed 2026-12-08 09:08:43 UTC · home · Cartan. This is the fixed sequence and evidence map;
STATUS owns the current step. Operator release: decisions.majkee.md §8.

## Track — five useful steps

| Step | Work | Evidence that lets us move on |
|---|---|---|
| 1. Find the presentation surface | Check native Linux-window hosting and existing PTY renderers against the installed Sublime API. | Say exactly which path is supported, unverified or unavailable through the documented API. No native-host claim from a theme, subprocess or image alone. |
| 2. Prove a real shell | Use a newly owned private tmux/socket and synthetic interactive zsh with one known custom function and completion fixture. Then investigate the operator’s missing-function case by controlled comparison. | The known function executes and completion works; expected startup/config differences are recorded without exposing environment secrets. |
| 3. Prove resizing and recovery | Present the selected candidate in an isolated editor/display. Test 80×24 → 120×36 → 80×24, keyboard input, redraw, detach/reconnect, and close/reopen. Exercise an explicit size policy with a second owned viewer. | Actual PTY sizes and rendered observations agree; process identity and recovery are accounted for. No existing seat is split or resized. |
| 4. Match the workspace | Read the Markdown palette/font and apply an approximation only to the disposable test presentation. | Legible text, selection, cursor and ANSI colours; theme tokens and approximation limits stated. |
| 5. Check and decide | A bounded independent non-author reads the evidence and checks the promised behaviour and limits. | One compact feasibility result and next implementation step for Majkee’s GO/STOP. |

Step 1 is source inspection. Steps 2–4 use disposable owned fixtures only; the precise
candidate, commands and predictions are fixed before each run. A renderer fork or bespoke
native host is not silently selected by this track. Native-hosting failure is a useful result.
Markdown tags, read-via-pin and agent delivery remain later scope.

## First source check — observed locally

- Installed CLI previously reported Sublime build 4215 (`subl --help`, read-only).
- Public Python API source: `/opt/sublime_text/Lib/python314/sublime.py`.
  SHA-256: `e27d3121e8f30915ba8094c16e802d27c275ee350cf551b3a0dec5fa19a0e406`.
- Lines 1403–1407: `Window.hwnd()` describes a platform-specific window handle and explicitly
  says **Windows only**. This does not expose a Linux editor-group hosting surface.
- Lines 1429–1442: `new_html_sheet()` explicitly uses **minihtml**, with a target group.
  It is an HTML presentation surface, not evidence of a browser engine or native-widget host.
- Lines 1717–1721 expose `set_layout`; lines 3340–3342 expose `View.viewport_extent`.
  They supply layout and view geometry, not an external terminal renderer.
- AST inspection of public Window/View/Sheet/HtmlSheet methods found layout/extent/HTML
  facilities but no method named for native embedding or an external-widget container.
  **Bounded negative finding:** no supported native Linux-terminal host was identified in
  this public wrapper. This does not prove that an unsupported OS-level technique is impossible.
- The scoped installed-package listing contains `Packages/Terminal`, not Terminus.
  `Terminal/Terminal.py:148–165` launches a separate process with cwd and inherited/modified
  environment. Its settings document those environment overrides. This is a launcher, not
  evidence of an embedded renderer; the operator’s missing-zsh-function cause remains unknown.
- Executables found by `command -v`: tmux, zsh, konsole, kwin_wayland, Xwayland, bwrap.
  Presence is not a successful runtime/isolation test. No executable above was launched as a GUI.

Read-only commands used: `git rev-parse HEAD`, `git branch --show-current`, scoped package
filename enumeration, `command -v`, `rg`/`sed` on the cited API/package sources, and Python AST
inspection of those four public classes. Outcomes are the source facts above; no native handle,
operator process state or shell environment values were queried.

## Existing isolation source — inspect/reuse before building more

`/home/hruzam/unikuklatrix/nablarva/toolbox/sublime-observer/tests/disposable_trial.py`,
lines 411–443, shows an earlier disposable portable Sublime Data profile, private HOME/runtime,
network/abstract-socket separation with bwrap, private virtual KWin/Xwayland display and process
ownership markers. It launches its own copied editor, not the operator’s executable instance.
Its hardcoded `/tmp/nablarva-observer-4215/` paths, X display :71 and owned-process cleanup must
be checked and replaced by this line’s own fixture contract before reuse. No existing trial
folder, reserved session or live process is borrowed. This is reusable source evidence only.

## Sources for step 1 — already consulted in this sitting

- https://www.sublimetext.com/docs/api_reference.html — public views, sheets, groups and layouts.
- https://www.sublimetext.com/docs/minihtml.html — limited HTML/CSS renderer; special HTML tags do not become native widgets.
- https://github.com/randy3k/Terminus — existing terminal view/panel, shell cwd and placement hooks.
- https://github.com/randy3k/Terminus/issues/465 — reported tmux blank rendering; a test risk, not a local reproduction.
- https://userbase.kde.org/Konsole — an embeddable KPart exists for compatible host applications.
- https://invisible-island.net/xterm/manpage/xterm.html — `-into` takes an X window id; not a Sublime-group API.
- https://doc.qt.io/qt-6/qwindow.html#fromWinId — foreign-window hosting is platform-dependent.
- https://zsh.sourceforge.io/Doc/Release/Files.html — interactive/login startup distinctions.

## First probe specification — before running anything

**Question:** can this line start a fully owned synthetic interactive zsh under a private tmux
server, run a known custom function, and observe deterministic size changes without any editor?
This separates shell/startup/resize mechanics from the still-unverified presentation surface.

- Give the probe a unique temporary root and tmux socket; no default or standing test server.
- Use synthetic zsh startup files, controlled nonsecret environment and an explicit interactive
  invocation. The custom function returns a fixed nonce; the fixture records the source path loaded.
- Expected: the nonce and loaded-fixture marker match; reported terminal dimensions follow the
  three requested sizes; the same shell identity/cwd survives; no unexpected live target is touched.
- Failure: startup fixture skipped, function unavailable, size mismatch, lost shell or unexpected
  endpoint. Preserve raw output and stop that probe; do not broaden to the operator’s shell/editor.
- Completion, full rendering, keyboard/mouse behaviour, colours and GUI embedding are not proved
  by this shell-only test. Those remain explicit later checks.
- Cleanup targets only the newly owned server/processes and records their absence by exact identity.
- Probe code belongs in this line’s dedicated development worktree; any witnessed run uses its
  clean named run worktree under `docs/test-places.md`. Fixture paths do not exist yet.

## Running Sublime

No test here blocks, closes, reloads, installs into or changes the live editor. If a later useful
step requires interference, tell Majkee the exact effect and recovery first. This instruction
is not an excuse for asking him to approve each isolated read or synthetic check.

## Unverified

Native Linux-window projection into a Sublime group; actual isolated launch on this host today;
Terminus compatibility; the operator’s actual custom-zsh-function failure; GUI completion,
rendering/input; multi-viewer resize policy; focus, clipboard, theme match, restart and GUI cleanup.
No capability or session gate is accepted by this document alone.

## Reporting and test autonomy — operator addition

- At each material phase/build boundary, Cartan gives eSharp one compact report: outcome,
  actual test evidence, failures/limits and the next phase. No report per loop, retry or command.
- Reports live in this bed; eSharp receives a file pointer through the existing verified carrier.
  Do not write new slice notes into eSharp’s folder. Keep drafted, submitted and consumed distinct.
- A one-time track/setup notice establishes this arrangement; it is not called a completed build.
- Run authorized tests autonomously; use bounded independent agent help when useful. Involve
  Majkee only when a necessary check remains impossible with the available tools/help, naming
  the precise missing capability and a concrete resource request. Give advance notice before
  any unavoidable disturbance of his live editor.
- Evidence: decisions.majkee.md §9. This changes reporting and carriage, not the X0 gate.

## Exploratory shell baseline — milestone evidence

Probe01 failed the immediate post-shrink PTY-size assertion. Probe02 retained that expected
size, observed tmux geometry separately, and waited for actual PTY convergence: the final shrink
had three old-size samples before the new size. It passed synthetic function loading, real
Tab-driven completion, three sizes, persistent shell/cwd and exact-socket cleanup. Root checked
the JSON values and independently queried server absence. Evidence: probe-01/probe-02
expectations, source snapshots and result JSON files in this raw folder. These development
diagnostics do not qualify the GUI or close the independent-check requirement.

Phase report: ../_bus/02.cartan.point.md. This milestone supplies shell/resize facts for the
next isolated presentation experiment; it does not select or claim a native hosting surface.
