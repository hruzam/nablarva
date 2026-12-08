"""
editor_pin.py — Sublime Text plugin
Experiment : experiments/editor-pin-sublime/
Hypothesis : H5 / H6 — editor line-pin → agent context wire (H5); pin mastering (H6)
Paths      : A (clipboard) · C (tmux send-keys) · B (MCP stub) · D (append-only store)

H6 change: Path D now writes to ONE global store ~/.wires/pins.jsonl (scope-neutral
rendezvous), tags each pin with its git root (walk-up-to-.git from the pinned file),
and keeps session as a vestigial annotation only — binding is read-time (claim-pins.sh).

v1.1 controls hotfix (2026-07-18):
  - Duplicate skip at write time (last-line check, no store rewrite)
  - EditorPinAddressCommand  — address-only pin with prompt text
  - EditorPinJumpCommand     — player-style pin navigation (next/prev/index), read-only
  - EditorPinTagStartCommand — mark range start with gutter region
  - EditorPinTagEndCommand   — capture range → single pin with line_end field + blik
  - Strengthened clipboard feedback (→ CLIPBOARD + byte/line count + console print)
  - EditorPinOpenTargetCommand — open file path under cursor (follows file addresses in MD docs)

Install: copy to Packages/User/ and reload Sublime Text.
"""

import datetime
import os
import subprocess
from typing import Optional

import sublime
import sublime_plugin

import sys as _sys
import os as _os
_here = _os.path.dirname(_os.path.abspath(__file__))
if _here not in _sys.path:
    _sys.path.insert(0, _here)
import pin_core
# pin_core is imported as a top-level module, so Sublime's own plugin reload never refreshes it.
# Reload it here so an updated pin_core.py takes effect without restarting Sublime.
import importlib as _importlib
pin_core = _importlib.reload(pin_core)


# ── plugin-level state ─────────────────────────────────────────────────────────

# Range-pin start: keyed by view.id() → {"file": str, "line": int (1-based), "region_key": str}
_range_start = {}   # type: dict

# Jump navigation index (into the global store list, 0-based)
_jump_index = 0     # type: int


# ── shared helper ──────────────────────────────────────────────────────────────

def _build_pin(view, context_lines=3):
    """
    Thin adapter: extract view state and delegate math to pin_core.build_pin.

    Returns dict:
        file      — absolute path (or "(unsaved buffer)")
        line      — 1-based line number
        snippet   — context_lines above + below the cursor line
        formatted — ready string: "file:line\n---\nsnippet\n---"
    """
    file_path = view.file_name() or "(unsaved buffer)"
    row, _    = view.rowcol(view.sel()[0].begin())
    text      = view.substr(sublime.Region(0, view.size()))
    return pin_core.build_pin(file_path, text, row, context_lines)


# ── Path A — clipboard flush ───────────────────────────────────────────────────

class EditorPinClipboardCommand(sublime_plugin.TextCommand):
    """
    Path A: copy pin (file:line + context snippet) to system clipboard.
    Manual paste into agent prompt — zero infrastructure.

    Args:
        context_lines (int): lines of context above/below cursor. Default 3.
    """

    def run(self, edit, context_lines=3):
        pin = _build_pin(self.view, context_lines)
        text = pin["formatted"]
        sublime.set_clipboard(text)
        byte_count = len(text.encode("utf-8"))
        line_count = text.count("\n") + 1
        msg = (
            f"Pin A → CLIPBOARD  {pin['file']}:{pin['line']}"
            f"  [{byte_count}B / {line_count}L]"
        )
        sublime.status_message(msg)
        print(f"[editor_pin] {msg}")


# ── Path C — tmux send-keys pipe ───────────────────────────────────────────────

class EditorPinTmuxCommand(sublime_plugin.TextCommand):
    """
    Path C: send pin to active (or named) tmux pane via send-keys.
    No server. Ephemeral. Requires tmux as terminal host.

    Args:
        context_lines (int): lines of context. Default 3.
        tmux_target   (str): pane target — empty = current pane.
                             Examples: "" · "%3" · "mysession:1.0"
    """

    def run(self, edit, context_lines=3, tmux_target=""):
        pin     = _build_pin(self.view, context_lines)
        payload = pin["formatted"].replace("'", "'\\''")          # shell-safe
        target  = ["-t", tmux_target] if tmux_target else []
        cmd     = ["tmux", "send-keys"] + target + [payload, ""]  # trailing "" = no Enter

        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                label = f" ({tmux_target})" if tmux_target else ""
                sublime.status_message(f"Pin C → tmux{label}  {pin['file']}:{pin['line']}")
            else:
                sublime.error_message(f"tmux send-keys failed:\n{result.stderr.strip()}")
        except FileNotFoundError:
            sublime.error_message("Pin C: tmux not found — is tmux running as terminal host?")
        except subprocess.TimeoutExpired:
            sublime.error_message("Pin C: tmux send-keys timed out.")


# ── Path B — MCP resource server (stub) ────────────────────────────────────────

class EditorPinMcpCommand(sublime_plugin.TextCommand):
    """
    Path B: POST pin to a local MCP resource server.
    STUB — server not yet built. Fires the correct request shape; fails gracefully.

    Expected server endpoint: POST http://localhost:<port>/pins
    Body: { session_id, file, line, snippet }

    Session ID resolution order:
        1. command arg  session_id
        2. env var      MCP_SESSION_ID
        3. fallback     "default"

    Args:
        context_lines (int): lines of context. Default 3.
        session_id    (str): agent session label. Optional.
        port          (int): MCP server port. Default 8765.
    """

    _DEFAULT_PORT  = 8765
    _DEFAULT_ROUTE = "/pins"

    def run(self, edit, context_lines=3, session_id=None, port=None):
        import json
        import urllib.error
        import urllib.request

        pin        = _build_pin(self.view, context_lines)
        session_id = session_id or os.environ.get("MCP_SESSION_ID", "default")
        port       = port or self._DEFAULT_PORT
        url        = f"http://localhost:{port}{self._DEFAULT_ROUTE}"

        body = json.dumps({
            "session_id": session_id,
            "file":       pin["file"],
            "line":       pin["line"],
            "snippet":    pin["snippet"],
        }).encode()

        req = urllib.request.Request(
            url, data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        try:
            with urllib.request.urlopen(req, timeout=3) as resp:
                sublime.status_message(
                    f"Pin B → MCP ({resp.status})  session={session_id}"
                )
        except urllib.error.URLError as e:
            # graceful fail — stub behaviour expected
            sublime.status_message(
                f"[Pin B stub] MCP server not running ({e.reason}) — pin not sent"
            )
        except Exception as e:
            sublime.status_message(f"[Pin B stub] {e}")


# ── Path D — append-only store (H6: global store + root evidence) ─────────────

class EditorPinStoreCommand(sublime_plugin.TextCommand):
    """
    Path D: append pin to the global store ~/.wires/pins.jsonl.

    H6 change: ONE global store (scope-neutral rendezvous at the filesystem
    boundary).  Each pin is tagged with `root` — the git-root directory found
    by walking up from the pinned file's directory.  Fallback for files not
    under git: the file's own dirname.  Unsaved buffers: root omitted (None).

    `session` is kept as a vestigial annotation for traceability; it is NOT
    used for binding or claiming.  Binding is read-time (claim-pins.sh).

    Args:
        context_lines (int): lines of context above/below cursor. Default 3.
        session_id    (str): vestigial annotation. Optional.
    """

    def run(self, edit, context_lines=3, session_id=None):
        import json as _json
        pin        = _build_pin(self.view, context_lines)
        session_id = session_id or os.environ.get("MCP_SESSION_ID", "default")

        # Duplicate check: read last line cheaply; skip if same file+line.
        last_raw = pin_core.read_last_line(pin_core.GLOBAL_STORE)
        if last_raw:
            try:
                last_rec = _json.loads(last_raw)
                if (last_rec.get("file") == pin["file"]
                        and last_rec.get("line") == pin["line"]):
                    sublime.status_message(
                        f"pin duplicate — skipped  {pin['file']}:{pin['line']}"
                    )
                    return
            except _json.JSONDecodeError:
                pass  # malformed last line — proceed with append

        ts   = datetime.datetime.utcnow().isoformat() + "Z"

        # Root evidence: walk up to .git; fallback to file's own dirname.
        root = pin_core.find_git_root(pin["file"])
        if root is None and pin["file"] != "(unsaved buffer)":
            root = os.path.dirname(os.path.abspath(pin["file"]))
        # unsaved buffers: root stays None → omitted from record

        jsonl_line = pin_core.serialize_jsonl(pin, session_id, ts, root=root)
        pin_core.append_to_store(pin_core.GLOBAL_STORE, jsonl_line)

        root_label = f"  root={os.path.basename(root)}" if root else ""
        msg = f"Pin D → store  {pin['file']}:{pin['line']}{root_label}"
        sublime.status_message(msg)
        print(f"[editor_pin] {msg}")


# ── Undo last pin ──────────────────────────────────────────────────────────────

class EditorPinUndoCommand(sublime_plugin.TextCommand):
    """
    Undo: remove the last appended line from the global store ~/.wires/pins.jsonl.
    Safe no-op if the store is empty or does not exist.

    H6 change: retargeted to the global store — no session arg needed for
    store resolution (kept in signature for API stability; ignored).

    Args:
        session_id (str): ignored in H6; kept for API stability.
    """

    def run(self, edit, session_id=None, at_current=False):
        import json as _json
        global _jump_index
        store_path = pin_core.GLOBAL_STORE

        if not os.path.exists(store_path):
            msg = "Pin undo: no store found"
            sublime.status_message(msg)
            print(f"[editor_pin] {msg}")
            return

        if not at_current:
            # Default: cheap tail-truncate — no full file read/rewrite needed.
            with open(store_path, "r") as f:
                lines = [l for l in f.read().splitlines() if l.strip()]

            if not lines:
                msg = "Pin undo: store already empty"
                sublime.status_message(msg)
                print(f"[editor_pin] {msg}")
                return

            with open(store_path, "w") as f:
                f.write("\n".join(lines[:-1]) + ("\n" if len(lines) > 1 else ""))

            msg = "Pin undo → removed last pin from global store"
            sublime.status_message(msg)
            print(f"[editor_pin] {msg}")
            return

        # at_current=True: remove the pin at _jump_index from the store.
        with open(store_path, "r") as f:
            lines = [l for l in f.read().splitlines() if l.strip()]

        if not lines:
            msg = "Pin undo: store already empty"
            sublime.status_message(msg)
            print(f"[editor_pin] {msg}")
            return

        n = len(lines)
        # Clamp stale index to last valid record.
        i = min(_jump_index, n - 1)

        # Extract file and line from the record being deleted (best-effort).
        deleted_file = "?"
        deleted_line = "?"
        try:
            rec = _json.loads(lines[i])
            deleted_file = rec.get("file", "?")
            deleted_line = rec.get("line", "?")
        except _json.JSONDecodeError:
            pass

        # Drop the record at index i and rewrite.
        remaining = lines[:i] + lines[i + 1:]
        new_n = len(remaining)

        with open(store_path, "w") as f:
            if remaining:
                f.write("\n".join(remaining) + "\n")

        if not remaining:
            msg = "Pin undo: store now empty"
            sublime.status_message(msg)
            print(f"[editor_pin] {msg}")
            _jump_index = 0
            return

        # Keep _jump_index valid after deletion.
        if _jump_index >= new_n:
            _jump_index = new_n - 1

        msg = f"Pin undo → removed pin {i + 1}/{n} from store  {deleted_file}:{deleted_line}"
        sublime.status_message(msg)
        print(f"[editor_pin] {msg}")


# ── Clear all pins ────────────────────────────────────────────────────────────

class EditorPinClearCommand(sublime_plugin.TextCommand):
    """
    Clear: remove ALL pins from the global store ~/.wires/pins.jsonl.
    Truncates the file to zero bytes (does not delete the file — store dir stays intact).
    Safe no-op if store does not exist.
    Prompts for confirmation via ok_cancel_dialog before wiping.
    """

    def run(self, edit):
        store_path = pin_core.GLOBAL_STORE
        if not os.path.exists(store_path):
            msg = "Pin clear: no store found — nothing to clear"
            sublime.status_message(msg)
            print(f"[editor_pin] {msg}")
            return

        # Count lines for the confirmation dialog.
        with open(store_path, "r", encoding="utf-8") as fh:
            n = sum(1 for l in fh if l.strip())

        if n == 0:
            msg = "Pin clear: store already empty"
            sublime.status_message(msg)
            print(f"[editor_pin] {msg}")
            return

        confirmed = sublime.ok_cancel_dialog(
            f"Clear ALL {n} pin(s) from store?\n{store_path}",
            ok_title="Clear"
        )
        if not confirmed:
            sublime.status_message("Pin clear: cancelled")
            return

        # Truncate.
        with open(store_path, "w", encoding="utf-8") as fh:
            pass  # empty write = truncate

        msg = f"Pin clear → store emptied  ({n} pin(s) removed)"
        sublime.status_message(msg)
        print(f"[editor_pin] {msg}")


# ── Address-only pin ───────────────────────────────────────────────────────────

class EditorPinAddressCommand(sublime_plugin.TextCommand):
    """
    Path D variant: append an address-only pin to the global store.

    Captures the current buffer's absolute path and line, but leaves snippet
    empty.  The formatted field is "<prompt_text> <abs_path>", making it easy
    to hand a 'context sources are here' style pointer to an agent without
    pasting full code context.

    Also mirrors the formatted string to the clipboard so the operator can paste
    it immediately if needed.

    Args:
        prompt_text (str): prefix written before the file path in formatted.
                           Default "context sources are here:".
    """

    def run(self, edit, prompt_text="context sources are here:", target_file=None):
        file_path = target_file or self.view.file_name() or "(unsaved buffer)"
        # expand ~ if present
        file_path = os.path.expanduser(file_path)

        if target_file is not None:
            # Explicit target: line number is meaningless; clipboard-only, not stored.
            line_num  = 0
            formatted = f"{prompt_text} {file_path}"
            sublime.set_clipboard(formatted)
            msg = f"Pin addr → clipboard  {file_path}"
            sublime.status_message(msg)
            print(f"[editor_pin] {msg}")
            return

        row, _    = self.view.rowcol(self.view.sel()[0].begin())
        line_num  = row + 1
        formatted = f"{prompt_text} {file_path}"

        session_id = os.environ.get("MCP_SESSION_ID", "default")
        ts         = datetime.datetime.utcnow().isoformat() + "Z"
        root       = pin_core.find_git_root(file_path)
        if root is None and file_path != "(unsaved buffer)":
            root = os.path.dirname(os.path.abspath(file_path))

        pin = {
            "file":      file_path,
            "line":      line_num,
            "snippet":   "",
            "formatted": formatted,
        }

        jsonl_line = pin_core.serialize_jsonl(pin, session_id, ts, root=root)
        pin_core.append_to_store(pin_core.GLOBAL_STORE, jsonl_line)

        # Mirror to clipboard for immediate paste.
        sublime.set_clipboard(formatted)

        msg = f"Pin addr → store + clipboard  {file_path}:{line_num}"
        sublime.status_message(msg)
        print(f"[editor_pin] {msg}")


# ── Pin navigation ─────────────────────────────────────────────────────────────

class EditorPinJumpCommand(sublime_plugin.TextCommand):
    """
    Player-style navigation through pinned locations in the global store.

    Reads the store on each invocation (READ-ONLY — never modifies the store).
    Cycles through all records; index wraps around.  Opens the pin's file at
    the pinned line using sublime.ENCODED_POSITION.

    Args:
        direction (str): "next" (default) or "prev".
        index     (int): if provided, jump directly to this 0-based index
                         instead of stepping from the current position.
    """

    def run(self, edit, direction="next", index=None):
        import json as _json
        global _jump_index

        store_path = pin_core.GLOBAL_STORE
        if not os.path.exists(store_path):
            msg = "Pin jump: no store found"
            sublime.status_message(msg)
            print(f"[editor_pin] {msg}")
            return

        with open(store_path, "r", encoding="utf-8") as fh:
            raw_lines = [l.strip() for l in fh.read().splitlines() if l.strip()]

        if not raw_lines:
            msg = "Pin jump: store is empty"
            sublime.status_message(msg)
            print(f"[editor_pin] {msg}")
            return

        records = []
        for raw in raw_lines:
            try:
                records.append(_json.loads(raw))
            except _json.JSONDecodeError:
                pass

        if not records:
            msg = "Pin jump: no valid records in store"
            sublime.status_message(msg)
            print(f"[editor_pin] {msg}")
            return

        n = len(records)

        if index is not None:
            # Direct jump to explicit index (clamped + wrapped).
            _jump_index = int(index) % n
        else:
            if direction == "prev":
                _jump_index = (_jump_index - 1) % n
            else:
                _jump_index = (_jump_index + 1) % n

        rec      = records[_jump_index]
        file_path = rec.get("file", "")
        line_num  = rec.get("line", 1)
        basename  = os.path.basename(file_path) if file_path else "?"

        if not file_path or file_path == "(unsaved buffer)":
            msg = f"pin {_jump_index + 1}/{n}: unsaved buffer at line {line_num}"
            sublime.status_message(msg)
            print(f"[editor_pin] {msg}")
            return

        # Open at the pinned line using ENCODED_POSITION ("file:line").
        target = f"{file_path}:{line_num}"
        self.view.window().open_file(target, sublime.ENCODED_POSITION)
        msg = f"pin {_jump_index + 1}/{n}: {basename}:{line_num}"
        sublime.status_message(msg)
        print(f"[editor_pin] {msg}")


# ── Range pin — tag start ──────────────────────────────────────────────────────

_RANGE_REGION_KEY = "editor_pin_range_start"


class EditorPinTagStartCommand(sublime_plugin.TextCommand):
    """
    Mark the current file+line as the start of a range pin.

    State stored in plugin-level _range_start dict keyed by view.id().
    A gutter/region marker is added so the start position is visible.
    Calling tag_start again on the same view replaces the previous start.
    """

    def run(self, edit):
        view     = self.view
        row, col = view.rowcol(view.sel()[0].begin())
        line_num = row + 1
        file_path = view.file_name() or "(unsaved buffer)"

        # Store start state.
        _range_start[view.id()] = {
            "file":     file_path,
            "line":     line_num,
            "row":      row,
        }

        # Add a visible gutter marker (scope "markup.inserted" gives a green icon
        # on most themes; falls back gracefully if the icon is absent).
        region = view.line(view.sel()[0].begin())
        view.add_regions(
            _RANGE_REGION_KEY,
            [region],
            scope="markup.inserted",
            icon="dot",
            flags=sublime.DRAW_NO_FILL | sublime.DRAW_NO_OUTLINE,
        )

        msg = f"Pin range START marked  {file_path}:{line_num}"
        sublime.status_message(msg)
        print(f"[editor_pin] {msg}")


# ── Range pin — tag end (capture) ─────────────────────────────────────────────

class EditorPinTagEndCommand(sublime_plugin.TextCommand):
    """
    Capture the range between the previously marked start and the current line.

    If a start tag exists in the SAME file:
        - Build ONE pin whose snippet spans from start line to end line.
        - Record gets line = start_line, line_end = end_line (open schema).
        - Clear the gutter marker.
        - Flash a brief blik (region highlight + timed removal).
        - Write the pin to the global store.

    If NO start tag exists (or start was in a different file):
        - Fall back to a normal single-line pin (context_lines=3).
        - Status warns about the fallback.

    Args:
        context_lines (int): context lines for the single-line fallback. Default 3.
        session_id    (str): vestigial annotation. Optional.
    """

    _BLIK_KEY = "editor_pin_blik"
    _BLIK_MS  = 400   # milliseconds the blik region stays visible

    def run(self, edit, context_lines=3, session_id=None):
        import json as _json
        view      = self.view
        vid       = view.id()
        row, _    = view.rowcol(view.sel()[0].begin())
        end_line  = row + 1
        file_path = view.file_name() or "(unsaved buffer)"

        start_info = _range_start.get(vid)
        is_range   = (
            start_info is not None
            and start_info["file"] == file_path
        )

        if start_info is not None and not is_range:
            # Cross-file start — warn and fall through to plain pin.
            msg = "Pin range: start was in a different file — falling back to plain pin"
            sublime.status_message(msg)
            print(f"[editor_pin] {msg}")

        session_id = session_id or os.environ.get("MCP_SESSION_ID", "default")
        ts         = datetime.datetime.utcnow().isoformat() + "Z"
        root       = pin_core.find_git_root(file_path)
        if root is None and file_path != "(unsaved buffer)":
            root = os.path.dirname(os.path.abspath(file_path))

        if is_range:
            start_row  = start_info["row"]
            start_line = start_info["line"]
            norm_start, norm_end = pin_core.normalize_range(start_line, end_line)

            # Build snippet from start line to current line (inclusive).
            text  = view.substr(sublime.Region(0, view.size()))
            lines = text.split("\n")
            # Clamp to valid range (start may be after end if cursor moved up).
            lo = min(start_row, row)
            hi = max(start_row, row)
            snippet = "\n".join(lines[lo : hi + 1])

            pin = {
                "file":      file_path,
                "line":      norm_start,
                "snippet":   snippet,
                "formatted": (
                    f"{file_path}:{norm_start}-{norm_end}\n---\n{snippet}\n---"
                ),
            }

            # Dedup check: compare file + line (start) against last store record.
            last_raw = pin_core.read_last_line(pin_core.GLOBAL_STORE)
            if last_raw:
                try:
                    last_rec = _json.loads(last_raw)
                    if (last_rec.get("file") == file_path
                            and last_rec.get("line") == norm_start):
                        msg = f"pin range duplicate — skipped  {file_path}:{norm_start}-{norm_end}"
                        sublime.status_message(msg)
                        print(f"[editor_pin] {msg}")
                        _range_start.pop(vid, None)
                        view.erase_regions(_RANGE_REGION_KEY)
                        return
                except _json.JSONDecodeError:
                    pass

            jsonl_line = pin_core.serialize_jsonl(
                pin, session_id, ts, root=root, line_end=norm_end
            )
            pin_core.append_to_store(pin_core.GLOBAL_STORE, jsonl_line)

            # Clear start marker.
            _range_start.pop(vid, None)
            view.erase_regions(_RANGE_REGION_KEY)

            # Blik: highlight the captured range briefly.
            blik_start = view.text_point(lo, 0)
            blik_end   = view.line(view.text_point(hi, 0)).end()
            blik_region = sublime.Region(blik_start, blik_end)
            view.add_regions(
                self._BLIK_KEY,
                [blik_region],
                scope="markup.inserted",
                flags=sublime.DRAW_NO_OUTLINE,
            )

            def _clear_blik():
                view.erase_regions(self._BLIK_KEY)

            sublime.set_timeout(_clear_blik, self._BLIK_MS)

            root_label = f"  root={os.path.basename(root)}" if root else ""
            snippet_lines = snippet.count("\n") + 1
            msg = f"Pin range → store  {file_path}:{norm_start}-{norm_end}{root_label}  snippet={snippet_lines}L"
            sublime.status_message(msg)
            print(f"[editor_pin] {msg}")

        else:
            # No start tag in this file — plain single-line pin fallback.
            pin        = _build_pin(view, context_lines)

            # Dedup check.
            last_raw = pin_core.read_last_line(pin_core.GLOBAL_STORE)
            if last_raw:
                try:
                    last_rec = _json.loads(last_raw)
                    if (last_rec.get("file") == pin["file"]
                            and last_rec.get("line") == pin["line"]):
                        msg = f"pin duplicate — skipped  {pin['file']}:{pin['line']}"
                        sublime.status_message(msg)
                        print(f"[editor_pin] {msg}")
                        return
                except _json.JSONDecodeError:
                    pass

            jsonl_line = pin_core.serialize_jsonl(pin, session_id, ts, root=root)
            pin_core.append_to_store(pin_core.GLOBAL_STORE, jsonl_line)

            root_label = f"  root={os.path.basename(root)}" if root else ""
            fallback_note = " (no start tag — plain pin)" if start_info is None else " (cross-file — plain pin)"
            msg = f"Pin D → store  {pin['file']}:{pin['line']}{root_label}{fallback_note}"
            sublime.status_message(msg)
            print(f"[editor_pin] {msg}")


# ── Open path under cursor ─────────────────────────────────────────────────────

# Characters that may appear in a file path token (does not include whitespace
# or shell-special chars that would never be in a plain path).
_PATH_CHARS = frozenset(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    "0123456789_./~+-"
)


def _extract_path_token(text, pos):
    # type: (str, int) -> tuple
    """
    Expand the token around character position `pos` using _PATH_CHARS.
    Returns (token_str, token_end_index) where token_end_index is the
    exclusive end position in `text` (points to the character after the token).
    token_str may be empty.
    """
    start = pos
    while start > 0 and text[start - 1] in _PATH_CHARS:
        start -= 1
    end = pos
    while end < len(text) and text[end] in _PATH_CHARS:
        end += 1
    return text[start:end], end


class EditorPinOpenTargetCommand(sublime_plugin.TextCommand):
    """
    Open the file path under the first cursor.

    Token extraction:
        Expands around the cursor using path-safe characters: [A-Za-z0-9_./~+-].
        Trailing :LINE or :LINE:COL suffix is parsed for ENCODED_POSITION.

    Resolution order (first existing path wins):
        1. expanduser(~)  — handles ~/... tokens
        2. absolute as-is — already an absolute path
        3. relative to the current file's directory
        4. relative to the git root of the current file (pin_core.find_git_root)

    On success: opens the file in the current window.
        When a :LINE suffix is present, opens with sublime.ENCODED_POSITION
        so Sublime jumps directly to that line.

    On failure: shows a status message with the token that was tried.
    """

    def run(self, edit):
        # type: (object) -> None
        view   = self.view
        cursor = view.sel()[0].begin()
        text   = view.substr(sublime.Region(0, view.size()))

        path_part, token_end = _extract_path_token(text, cursor)
        if not path_part:
            sublime.status_message("open-target: no path token at cursor")
            return

        # Parse optional :LINE or :LINE:COL suffix that follows the token.
        # The colon is not in _PATH_CHARS so it terminates the token; we inspect
        # the character at token_end directly — no search needed.
        line_part  = None  # type: Optional[int]
        col_part   = None  # type: Optional[int]

        after = token_end
        if after < len(text) and text[after] == ":":
            # Read first digit sequence (LINE).
            i = after + 1
            while i < len(text) and text[i].isdigit():
                i += 1
            if i > after + 1:
                line_part = int(text[after + 1:i])
                # Optionally parse a second :COL suffix.
                if i < len(text) and text[i] == ":":
                    j = i + 1
                    while j < len(text) and text[j].isdigit():
                        j += 1
                    if j > i + 1:
                        col_part = int(text[i + 1:j])

        # Resolve the path_part to an existing file.
        candidates = []  # type: list

        # 1. expanduser
        expanded = os.path.expanduser(path_part)
        candidates.append(expanded)

        # 2. absolute as-is (already covered if expanduser didn't change it,
        #    but add anyway to keep the logic explicit).
        if os.path.isabs(path_part):
            candidates.append(path_part)

        # 3. relative to current file's directory.
        current_file = view.file_name()
        if current_file:
            candidates.append(
                os.path.join(os.path.dirname(current_file), path_part)
            )

        # 4. relative to git root of the current file.
        if current_file:
            git_root = pin_core.find_git_root(current_file)
            if git_root:
                candidates.append(os.path.join(git_root, path_part))

        resolved = None  # type: Optional[str]
        for c in candidates:
            if os.path.exists(c):
                resolved = os.path.normpath(c)
                break

        if resolved is None:
            sublime.status_message(
                f"open-target: not found — tried: {path_part}"
            )
            return

        # Build the open target string.
        if line_part is not None:
            if col_part is not None:
                open_target = f"{resolved}:{line_part}:{col_part}"
            else:
                open_target = f"{resolved}:{line_part}"
            view.window().open_file(open_target, sublime.ENCODED_POSITION)
        else:
            view.window().open_file(resolved)

        sublime.status_message(f"open-target → {resolved}")
