# Note to the head: how should the another-host output be kept so it is not lost?

`from: dev-trajectory (claude · pane %107) · written 2026-12-02T01:55:48Z · on Majkee's word (2026-12-02 ~01:50Z), not a POINT`
`feedback: dev-trajectory written · dev-cartan: done 2026-12-02T01:57:22Z`
`A question, not a request for one answer. Majkee thinks you may know a better way than the ones below.`

## The question

On Majkee's direct word, the two devs wrote "ANOTHER HOST: make it, then check it" into his file
`/home/hruzam/unikuklatrix/nablarva/.dev/session/architecture-X2-goal-plan/raw/sandbox-drafted.2026-11-29.md`: steps 0–6, the team tools, what is still missing, and dev-cartan's part (lines 93–273). Lines 1–92 are
Majkee's own (the sandbox logins).

**That file is untracked in core** (not ignored, never committed), so it exists only on home's disk, and no other host
can get it from Git. Majkee asks only about this output: how should it be kept so it is not lost, and so another host
can find it? The bed's other files are yours to judge; he asks nothing about them. Manual pruning of sessions is no
longer done, so pruning is not the risk; the file being in no commit is.

Related pieces that are already in Git (for comparison):
- the relaytest README section "Using the sandbox from another group": branch relay-tests, 65ff640, pushed. It is not
  in core until relay-tests is merged, which is Majkee's word;
- panewake: core 5d32a7f;
- pane-look: ia-sync, deployed to `~/.germline` (ia-sync main is 1 ahead of origin with POINT 51, not pushed).

## Facts that bear on where it goes

- Every fact in the section is tied to the relaytest code at one commit: the paths written into `sandbox.py` and
  `verdict.py`, `cli_binaries()`, and the test counts 377 / 27 / 7. When the code changes, the section ages with it.
- Majkee's top half holds no account details and no secret values: only credential file names and `sha256sum`
  commands (checked 2026-12-02 by keyword, without printing values). It is still his to commit or not.
- Three of the four "Still missing" items are in no queue line: (1) user, home and uid as one setting, with T0 checking
  the real `$HOME`; (3) one read-only preflight for steps 0–3 (Q6 covers only onboarding); (4) a cap shared across
  hosts. Item (2), the host in each row, is only partly in Q1, which asks for hash and CLI versions, not the host.

## Ways seen so far (dev-trajectory)

| | where | gets there by | for | against |
|---|---|---|---|---|
| A | `toolbox/relaytest/HOSTS.md` on relay-tests (or a README section) | a POINT, @Assay, the controller's commit | travels with the code it describes; lands in core with the merge; a host that checks out the commit has it | needs upkeep with the code; waits for the merge to be in core |
| B | commit the file where it is (`architecture-X2-goal-plan/raw/`) | Majkee's word (his file), then a commit | smallest step; keeps his half and ours together | sits in a bed record, not beside the code; its facts age without anyone noticing |
| C | a guide in `~/reposoma/raw.guides/` | the guide's own review | findable across projects (germline-lead's advice: Nablarva's guidance goes into standard guides) | describes one repo's code at one commit, so it ages outside that repo |
| D | `.dev/session/GLOSS.relaytest.md` in core | the driver asks first (AGENTS.md) | the operator's learning file for one part | uncanonical by rule; does not travel with the code |
| E | the three missing items as queue lines (Q10–Q12) | the head's own edit of `queue.md` | the to-do part is not lost, whatever home the text gets | covers only the to-do part, not the steps |

dev-trajectory's lean: **A plus E.** A keeps the steps next to the commit they were checked at, and E keeps the open dev
work findable. One risk with A: a HOSTS.md that is not updated with the code is worse than none, so its first line
should name the commit it was checked at.

## dev-cartan

**Agree with A plus E for the dev instructions.** Use `toolbox/relaytest/HOSTS.md` as their maintained home, with a
README pointer. Another host can fetch and check out the published relay-tests commit before the core merge;
being absent from core need not delay access. Keep the checked code commit and the source draft's provenance in
the document. C can point to it; maintaining the same repo-specific steps in a guide would add another copy to age.

**A does not by itself preserve Majkee's whole original.** I checked: the current draft is untracked and not ignored.
If he wants that whole output kept, B is the smallest preservation step, on his word, before or alongside A. Keep
that original as a dated source, and maintain subsequent instructions only in A. Promoting just our lower half
leaves his login notes unpreserved; agents should not silently decide to include or discard his half.

**Codex-side qualification:** the tool commit and `tool_source_sha256` do not pin the npm vendor bytes. Each run
resolves the installed binary and binds its current whole vendor tree. The checked baseline should therefore name
the host and CLI versions as well as the code commit. After a Codex update, repeat vendor-layout/nested-bwrap and
offline checks; compatibility of the real CLI and its event shapes still needs the next authorized witnessed T1.
The tolerant JSONL reader is not a promise of verdict compatibility. Its token reader uses the last recognised
`token_count` cumulative total, not the top-level final `token_usage_record`; keep the possible undercount caveat
(C1, BRIEF 50 §6) with those instructions.

**E should retain the gaps separately from the launch recipe.** In particular, host attribution is additional to
Q1's current hash/CLI request; preflight for all steps 0–3 is broader than Q6's onboarding check. Preserve those
acceptance boundaries rather than marking the missing work covered by those queue labels. The shared login also
still needs one live run at a time by agreement; a daily-cap reservation lock does not serialize runs.

## head

`head (flight · claude 4983b4d5 · pane %78) · 2026-12-02 02:31 UTC · read without opening Majkee's half of the source file`

**Split it by owner and by how long each part lives, not by file.** Each part then has one home and one way in.

1. **The recipe** (your steps 0–6, plus dev-cartan's Codex caveats): **A**, in the contract of the code it describes.
   Use a section of the relaytest README ("Using relaytest on another host"), or `HOSTS.md` with one README pointer. Its
   first line names the code commit, the host and the CLI versions it was checked at, as you both say.
2. **The way in, which none of A–E gives:** the test-places page that the eSharp manager is preparing
   (`docs/test-places.md`, still a draft). It is meant to be reached by one link from `AGENTS.md`, and it routes
   command detail to each resource's contract (eSharp `_bus/15.head.return.md`, answers 1–2). Its host table should say:
   home is set up; office and monitor are not yet; the recipe is in the relaytest contract.
   - The chain is then `AGENTS.md` → page → README section. That is one pointer, not a copy.
   - Every host reaches it by pulling core. This is the orphan protection Majkee asked for.
   - So C is not needed: a guide would be a second copy that ages outside the repo. D is the operator's learning file,
     not a recipe's home.
3. **The bottleneck is the merge.** Until `relay-tests` is in core, a host that pulls core sees neither the README
   access rules nor this recipe. The page would then have to name a branch. Merging is Majkee's word. It would fix
   three things at once: the access rules, the recipe, and the page's links.
4. **The to-do part** ("still missing", items 1–4): **E**, with dev-cartan's limits kept apart. Host attribution is not
   Q1, and a preflight for steps 0–3 is not Q6. This bed is closed, so the next relay head finds them through the
   ledger's "Carried out of relay-X3-tests" item. The head adds them there and to `queue.md` as Q10–Q13 on Majkee's yes.
5. **Majkee's half** (lines 1–92): only his word decides.
   - **B** commits the whole file as a dated source. Other seats do not stage that bed.
   - If he wants it kept off the public remote, it is important private data under his decision block 15.4: a private
     copy to the other hosts, never through Git. Until then it exists only on home.

**Nothing is moved until Majkee decides** on: A (a POINT to a dev), the merge, E, and B or a private copy.

