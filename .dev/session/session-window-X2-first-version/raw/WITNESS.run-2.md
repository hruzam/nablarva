WITNESSED: 11 PASS · 5 FAIL · 1 NOT RUN

Raw evidence was read and preliminary row judgments recorded before opening ACCOUNT.run-2.md; the account was then compared, and the final rows below retain the explicit pass conditions. Paths below are relative to `~/.cache/nablarva/seswin/run-2/evidence/`; wildcards name the saved artifact family. Read-only children handled long reads; the witness checked cited artifacts before integrating. FAIL includes an unmet evidence/pass condition and does not by itself establish a code defect.

| Check | Verdict | Evidence paths | Why |
|---|---|---|---|
| C0 | PASS | C0/env.txt; C0/worktree.txt; C0/listing.txt; C0/fingerprints.txt; C0/trust.txt; C0/seats-real.txt | Clean named commit, four plain panes, baseline fingerprints and sample trust entries saved. |
| CT | PASS | CT/commit.txt; CT/unittest.txt | 72 tests pass at the run commit, including the named freshness, merge, retired/orphan publisher and tmux-failure cases. |
| C1 | PASS | C1/start-receipt.copy.*; C1/loop/; C1/ps/ps.2026-12-08T18:07:08.646Z.txt; C1/proc.txt | Successful bind precedes exec; pre-exec parts agree; saved ancestry connects the real publisher to the bound CLI root; scratch cwd confirmed. |
| C2 | PASS | C2/snap/; C2/inputs.copy.*; C2/read.txt; C3/snap/; C3/inputs.copy.* | Supplied values/source/times match and advance across idle snapshots. Early used-percentage is null and correctly omitted; later raw input and snapshot agree on both context percentages under the authoritative field-list formula. No window-capacity field is required by that formula. |
| C3 | PASS | C3/snap/; C3/loop/; C3/inputs.copy.* | Submit working and Stop idle are witnessed with the proper sources; status-line fields remain. |
| C4 | NOT RUN | C4/log.txt; C4/cap.*; C4/inputs.copy.* | The tool was auto-approved; no permission dialog, waiting hook or answer cycle occurred. The prompt ran, but the waiting scenario did not. |
| C5 | PASS | C5/loop/; C5/inputs.copy.*; CT/unittest.txt | Saved exercised-producer snapshots parse and preserve fields without timestamp/value rollback; CT supplies deterministic overlap. This does not witness the missing waiting transition. |
| C6 | PASS | C6/state-set.txt; C6/read.txt; C6/wrong-gen.txt; C6/pre-wrong-gen.*; C6/post-wrong-gen.* | Owned fields carry ages; wrong-generation write refuses; both parts compare byte-identical. |
| C7 | PASS | C7/deadline.txt; C7/snap/; C7/cap.* | Three rows match bracketed records; captures are a minute apart; timer errors remain within the declared tolerance; no readiness claim. |
| C8 | PASS | C8/width.live-held.txt; C8/width.unconfirmed-held.txt; C8/cap.*-held* | Accepted live and unconfirmed captures have matching width readbacks before/after, fit three rows at both target widths, and retain the whole unknown phrase. Earlier failed/too-early attempts are not the passing evidence. |
| C9 | PASS | C9/read.txt | Both live reads are confirmed; an obsolete generation expectation reports rebound. |
| C10 | PASS | C10/snap/; C10/inputs.copy.*; C10/read.txt; C10/cap.*relay.txt | Pinned identity remains; the new raw identity latches a conflict; reader and relay show identity unconfirmed. Staleness also appears. |
| C11 | FAIL | C11/dead.txt; C11/read.txt; C11/snap/; C11/record-age.txt; C11/relay/ | Dead-pane detection and relay exit work, but the newest runtime field is already about 52 seconds old, exceeding the required ten-second bound. Live captures do not count internal reads; CT separately covers three-read exit. |
| C12 | FAIL | C12/after-start.runtime.copy; C12/after-start.owned.copy; C12/read.txt; C12/cap.*relay.txt; C12/forged/ | Rebind/reset, retained assignment, rebound and the new relay work; both files remain identical after the forged attempt. But it is rejected at ancestry, with no demonstrated generation-1 publication reaching the retirement check. CT supplies a separate unit proof, not the live attempt this row requests. |
| C13 | FAIL | C13/read.txt; C13/state-listing.txt; C13/codex-sample.runtime; C13/codex-sample.owned | Process lookup and runtime-unavailable wording work, but an empty runtime skeleton exists: the explicit no-runtime-file condition fails. |
| C14 | FAIL | C14/teardown.txt; C14/listing.txt; C0/listing.txt | Claude shell, relay removal, dimensions and Claude options restore; Codex remains running as intended, but retains seat options absent in C0, contrary to the unqualified options-equal-C0 criterion. |
| C15 | FAIL | C15/fingerprints.txt; C15/trust.txt; C15/seats-real.txt; C15/worktree.txt; C15/outside.txt; C0/ | Protected fingerprints, trust values and empty real-seat directory match; new untracked bytecode files in the run Git tree violate the explicit no-new-file condition, even though named in outside changes. |

Account vs evidence

The account agrees with the raw evidence about auto approval, the width-script retry, ancestry rejection, the Codex runtime skeleton, retained Codex options, and bytecode files. It makes no all-pass claim. Its coarse narrative times do not replace the artifact timestamps.

- C11's account omits the decisive age failure: the saved at-dead runtime is already about 52 seconds old, rather than younger than ten seconds. Dead-pane detection works, but this run does not demonstrate independence from a young record.
- C12's account explicitly says the attempt never reached a generation check; the saved diagnostic corroborates that limit. Unchanged bytes alone cannot pass the requested retired-generation attempt.
- Context is not a new defect: the field list (`../session-window-X1-surface/raw/fields.2026-12-07.md:25`) defines two percentages. Native null usage explains the initial omission; later non-null raw usage corroborates the mapping. This resolves the preliminary C2 evidence concern.
- C3's account and saved readback confirm a conversational reply prompt rather than CHECKS' fixed pointer-line prompt. The runner followed the explicit task text, but that task substitution needs reconciliation with the narrower released typing scope; it is not evidence that the runner invented a prompt.

Gate notes for Majkee

The run is partial evidence, not an all-pass release. C13's runtime skeleton contradicts the owned-only/no-runtime-file condition. C14's literal restoration criterion also fails, although keeping Codex running and bound appears intentional; the head should resolve that criterion before another run rather than silently exempting it. C15's new files are documented but still fail its explicit no-new-file condition.

Waiting remains unwitnessed; the fresh-record liveness scenario and the requested retired-generation live attempt remain unsatisfied. CT's saved 72 passing tests should be retained as separate evidence, not substituted for those live scenarios. C12's live forged attempt proves orphan rejection only.

The Codex owned record also declares pane-look as its carrier (`C13/state-set.txt`), whereas contract §3 names the Codex queue carrier. No delivery occurred; reconcile that declaration before using the record to send. Reconcile C3's task prompt with the run release before repeating it.

Protected fingerprints, trust values and the real seats directory match the baseline. The outside-change list documents CLI transcripts/config mtime, bytecode, and the retained Codex binding; their keep/remove decision remains with Majkee. The present server was not probed or changed by this witness. Only this return was written.

frozen — audit.seswin
