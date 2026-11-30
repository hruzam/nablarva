# audit2's pane-reading check — 2026-11-29
`seat: audit2 (claude · oraculum · %103) · for POINT 09 · reads only: list-panes on the group, capture-pane -e of %78, %66, %107`
`independence: PARTLY BROKEN. I did not open the auditor's file, but my capture of %66 showed its 4-line closing summary`
`("Working + empty placeholder + cursor column 2 together; caret alone cannot establish readiness"; topics named). Weigh overlap on those points as not independent.`
`marks: [seen] = read from a pane today · [known] = my knowledge of Claude Code's interface, not witnessed today`
`limits: seven reads. No dialog, copy mode or live suggestion was on screen, so items 2, 4 and the suggestion half of fact 2 are not witnessed.`
`%70 (lead) is cmd=claude with alternate_on=1 and an empty title, unlike the other Claude panes; I did not check whether this list holds there.`

## Check list (Claude pane), in the order I would look
1. **Is it the seat I mean?** Address by pane id only, always with `-t %N`. [seen] `tmux display -p` without `-t`, run from %103, answered `%78 head`: it
   describes the attached client's pane, not the caller's (`echo $TMUX_PANE` gave %103). [seen] the roster's `$36` is one of 20 grouped sessions sharing the
   same windows; the auditor's own read said `$62`. Session id is not part of a stable address. Read `#{pane_id} #{window_name} #{pane_current_command} #{pane_dead}`.
2. **Is tmux itself in the way?** `#{pane_in_mode}` must be 0: in copy mode the keys go to tmux, not to the agent [known].
3. **Find the input row by position, not by pattern.** It is the row at `#{cursor_y}`, starting `❯ `, between two horizontal rules, directly above the footer [seen %78, %107].
4. **Is there a dialog instead of that row?** [known] a permission or question dialog replaces the box and draws its selected option as `❯ 1. Yes`: the same
   glyph. A line typed there is an answer to the dialog. If the row at `cursor_y` is not `❯ ` between two rules, do not send.
5. **Is the row empty?** `capture-pane -p -e`, then look at that row only: nothing after `❯ ` and `#{cursor_x}` = 2. Dim text (`ESC[2m`) with caret 2 is a
   suggestion; any text with caret past 2, or `cursor_y` on a second wrapped row, is somebody's typing. Plain `-p` drops the dim attribute, so use `-e`.
6. **Is it busy?** [seen %78] busy shows a spinner line `* Choreographing… (1m 20s · ↓ 6.3k tokens)` above the box and `esc to interrupt` in the footer.
   [seen %107] idle shows a past-tense line `✻ Cooked for 38s · done 13:27` and no `esc to interrupt`. The input row and caret look identical in both.
7. **Is the screen settled?** Take the whole read twice, at least 1 s apart, and send only if both are equal. Read again 1 s after sending.

## Facts 1–6: what I would judge differently
- **1** Agree, with one limit: dim proves "not typed" only together with the caret. Dim is also used for hints and collapsed-output lines [seen].
- **2** The caret check holds for Claude as far as I know, in one direction only. Caret past column 2 means real text: sure, and the head's read-back today
  showed column 51 after its paste [seen in %78]. Suggestion leaves caret at 2: about 75% sure, [known], no suggestion was on screen during my reads.
  Caret at 2 does not prove empty: the typist may have moved to line start, or the caret may sit on an empty last line of a multi-line draft [known].
- **3** Not Codex-only. [seen %107] Claude draws a received message as `❯ [poke p19] read …` in the transcript, same glyph as the input row, told apart
  only by its grey background (`ESC[48;5;237m`) and by not being at `cursor_y`.
- **4** For Claude I expect it to be worse, about 60% sure, [known]: a line submitted into a busy pane is queued and can be taken up between tool calls of
  the running turn, so it can steer work in flight, not only start a new turn afterwards. Treat busy as "do not send" unless the POINT says otherwise.
- **5** Agree, and the footer is not the only source. [seen] `#{pane_title}` (`✳ head|*`) and the label on the box's top rule carry the session name and are
  not cut by width; `-e` on %78 also exposed a link with a remote-control session id. But these are names the seat sets itself, and they differ from the
  window: `audit2` is titled `audit|houston|*`, `dev-trajectory` is `trajectory`. None of them is the session id.
- **6** Agree; item 7 is my answer. One read is never enough, before or after.

## One thing I would add
**A pane can show another pane.** [seen] My capture of %78 contained, inside a tool-output block, a full `❯ [poke p21] …` line: the head's own capture of
my pane, replayed in its transcript. A search of a screen for `❯`, `[poke` or `esc to interrupt` can match such a picture of some other pane, or of this
pane a minute ago. Every check above must be tied to a position (`cursor_y`, the rules, the last footer rows), never to a pattern found anywhere on screen.
