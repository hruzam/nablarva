# Auditor’s pane-reading check — 2026-11-29

Written independently from POINT 09 and a read of my own Codex pane %66. Confidence refers to this observed interface.

1. **Am I looking at the intended seat now?** Use `display-message -p -t %66` with `#{session_id} #{window_id} #{pane_id} #{pane_dead} #{pane_current_command}` and `capture-pane -p -t %66`. Match the visible thread id to the assignment. Pane, window and process names identify a location or executable; a resumed or replaced agent can occupy the same location. A truncated thread id leaves identity unresolved unless an independently verified current binding exists.
2. **Which screen am I reading?** Check `#{pane_in_mode}` and the full visible capture before locating the composer. Copy mode, a selector, transcript view or modal dialog changes what input would do. If the view is uncertain, defer the send. Read the footer and the area immediately above the composer for dialog choices and working indicators.
3. **Is a turn active?** A working indicator, interrupt hint or active tool display means the recipient can still act. An empty composer can coexist with active work. On %66 today I observed “Working”, “esc to interrupt”, an empty-looking placeholder and cursor column 2 simultaneously. A quiet screen alone leaves activity unknown. Queue acceptance can schedule work that begins later.
4. **Does the composer contain a draft?** Read the complete composer, including wrapped rows and any queued-message badges. Use `capture-pane -p -e -t %66` for rendition and `display-message -p -t %66 '#{cursor_x},#{cursor_y} #{pane_width}x#{pane_height}'` for cursor position. Dim text and a caret at the beginning are supporting clues only. A user can move the caret to the start of a real draft; wrapping can also return it to that column. A suggestion is an interface-specific interpretation requiring more than colour.
5. **Is that message in the composer, queue or history?** Locate it relative to the current input boundary and explicit queue labels. The `›` prefix occurs in Codex history too. My capture shows p20 above my response and the current composer, so p20 is already conversation input. Its visible presence establishes neither a pending queue item nor completion of its request.
6. **Has the display caught up?** Capture again after a short bounded interval if the frame just changed. After an authorized paste, verify the exact staged text across all wrapped rows before any submission. A first empty capture leaves staging uncertain. Wait and inspect; repeating the paste can duplicate it. A second look improves evidence but cannot reserve the composer against concurrent human input or a newly arriving message.

## My reading of the six facts

- **1.** The operator’s report supports “native suggestion” in that instance. `ESC[2m` establishes dim rendition; it carries no general promise that the input buffer is empty.
- **2.** I would treat the unexplained staged poke as occupied input. For Codex, confidence is high that column 2 alone is insufficient. Today’s empty placeholder uses it during an active turn. I have no verified general rule relating Claude suggestions to caret position, and a caret moved to the start defeats the proposed converse.
- **3.** Agree with the corrected reading. The message’s position in the transcript matters more than its prefix. I observed the same arrangement on my own pane today.
- **4.** Agree. A later turn can overlap another seat’s review. The send’s intended timing and file ownership need to allow that; “queued” supplies no exclusive execution window.
- **5.** Agree. Footers can fail to establish identity. The command name or pane title alone cannot repair that missing proof.
- **6.** Agree. A one-second delay worked in that observation. Treat the delay as a bounded recheck interval, never as a universal rendering guarantee.

## One addition

**Check tmux copy mode or another pane mode explicitly.** `#{pane_in_mode}` exposes a condition easy to miss in a cropped capture. It can change the destination or meaning of input even when the underlying application looks ready. The separate UI-view check still matters when this value is zero.

Observed metadata for this read was pane %66, window @64, session $62, 77×63, cursor 2,58, pane_in_mode 0, pane_dead 0, command codex. The footer showed thread 01a1ffdf-793f-76d2-8497-3f68f84a34a7. These are observations of this read.
