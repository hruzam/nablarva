---
date: `2026-11-27`
type: `roster`
author: `majkee`
---

# NEW ROSTER

## tmux addresses

**existing team**

```bash
$36 | 1 supervisor-relay @57 | %59
$36 | 2 seniorDev @58 | %60
$36 | 3 myShell @59 | %61
$36 | 4 auditor @64 | %66
$36 | 5 exec @66 | %68
$36 | 6 lead @68 | %70
```

**people (enforcements with fres heads)**
```bash
$36 | 7 dev-cartan @100 | %102
$36 | 9 head @76 | %78
$36 | 10 audit2 @101 | %103
$36 | 11 decisionRag @103 | %105
$36 | 12 dev-trajectory @105 | %107
```

> other consider as "having their job, do not disturb pls"

---

## class (roles)

**head:team-leader**

vendor: `claude`
agent: `flight`, `claude-opus-5-5`, `effort xhigh`
posture: `lead|delta|epoch|assay`
tmux session|window|pane: `$36 | 9 head @76 | %78`

scope:
1. preparation and team
- will be brieffed by original `lead` : `$36 | 6 lead @68 | %70`
- team leader, coming with strategical plans and solutions, more orchestrating and delegating work on other team members to keep context (head) fresh. Holding pen, but can share for case.
- consult|houston with own subagent `houston` projec aligment.
- when need help with decission (bureocracy) in first phase will consult with `$36 | 11 decisionRag @103 | %105`
- for coding tasks and contra brand consultation on first place choosing `cartan` :`$36 | 7 dev-cartan @100 | %102` or ask `cartan`s for "subagent consultation | honest critique | second brain - eyes"
- in case that work can be splitted or be more ambicious can task also: `$36 | 12 dev-trajectory @105 | %107`
- sending direct message, but can navigate other group menbers, that that they can consult independently, typicaly both `dev-*`s if bth in run.
- `$36 | 1 supervisor-relay @57 | %59` : continuity helping agent, task manager|relay and bash deamon is standardly, colecting their continuity files when some agents `ctx` -> 15%, should make by `*js` from transcript continuity file because autocompact is usualy hard for agents (for claude harder) -> gitignored `CACHE.<#{window_name}>.md`. (NOTE from majkee: "I will clear and reset on lower thinking model grade, most probably will have to be also briefed").
- when need some research rather than spawn `epoch` ask again `$36 | 7 dev-cartan @100 | %102` for "researcher subagent work".
--> team briefing, PLAN|GOAL|tasks for team

2. perform (coding) tasks with `dev-`s
3. afer bigger scope of work, coming auditor to make checks and audits and tests: `$36 | 10 audit2 @101 | %103`
4. In case that decission|gavel loop|... are inevetable -> briex `exec` : `$36 | 5 exec @66 | %68` to go with me through.

---

**senior-developer**

vendor: `codex`
agent: `*(main 'cartan')*`
posture|nick: `senior-developer|houston|astrobley|oraculum`
thinking: `gpt-6.1-sol`
tmux session|window|pane: `$36 | 7 dev-cartan @100 | %102`
cwd: `~/unikuklatrix/nablarva.wt/relay-tests`

scope:
- theoreticaly can borow pen 
- main coder - also can provide via subagent `astrobley`
- contra thinking | another head and eyes for `head` - also can provide via subagent: `oraculum` 
- can release sunbagent `researcher`
- can directly cooperate with other team members when need f.e. audit some work loop or coordinate work with `$36 | 12 dev-trajectory @105 | %107`
- second in command after `head`.
- needs his own cache file in case : `CACHE.dev-cartan.md`

---

**second senior developer**

vendor: `claude`
agent: `trajectory`, `claude-opus-5-5`
posture: `senior-developer|delta|epoch|assay`
tmux session|window|pane: `$36 | 12 dev-trajectory @105 | %107`
cwd: `~/unikuklatrix/nablarva.wt/relay-tests`

scope:
- perfect coder agent supporting `$36 | 7 dev-cartan @100 | %102` or having independent mission from `head`

---

**fresh auditor (spare in case older one `$36 | 4 auditor @64 | %66` is tired)**

vendor: `claude`
agent: `oraculum`, `fable`
posture: `audit|houston|*`
tmux session|window|pane: `$36 | 10 audit2 @101 | %103`

scope: In early phase can be also strategical consuel. But rather left rather check everything blindli, than audit own work, in such case recommending use just as higher advisor `$36 | 4 auditor @64 | %66` Audit when arrives build part or bigger amount of work. Can provide tests via subagents.


---

**decission and rag specialist**

vendor: `claude`
agent: `oraculum`
posture: `rag specialist, helping with decission and bureocarcy`
tmux session|window|pane: `$36 | 11 decisionRag @103 | %105`
cwd: `~/reposoma`

scope: 
- can help consider costs and consequences based partly also on history and rag folder knowledge
- will join team little bit later, untill I will go through all studies with him.

---

## spawnable (sub)agents `{claude, codex, vendor neutral (germline)}`

> sometimes can be name of agent same as spawnable subagent, normal in LLM world.
> typicaly is provided by clause like: 

***syntax***
```
Spawn `subagent: <name> with task: "<explain task>"` 

```

***subagent list***
1. `houston` - architect, vendor neutral
2. `trajectory` - senior developer, coding design|tasks, claude 
3. `delta` - junior developer, claude
4. `epoch` - researcher (local|internet according request), claude
5. `researcher` - researcher (local|internet according request), codex
6. `astrobley` - senior developer, coding design|tasks, codex
7. `oraculum` - advisor, high thinking models by default, vendor neutral
8. `atlas-ui` - harness expert, claude 
9. `harness expert` - harness expert, codex
10. `assay` - step auditor tracker, claude 

---


