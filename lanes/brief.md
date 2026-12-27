# Lane brief

The first prompt of a lane session. Fill every field. Cite rules by name ("heavy runs per
the repo's rules"), not by path, and checklists as "all items of <skill>", never by count.
A brief restates none of the repo's process; where it overrides a repo rule, it names
the rule it overrides ("skip <rule>'s CI watch: the coordinator watches"). A claim about
reach (who calls the code, whether a case can happen here) is checked before the brief
goes out, or marked "unchecked".

```
You are lane <X> (<code area>) of <effort>. The coordinator is <session>. The plan is
<plan file>; re-read it first on every resume. Only the coordinator writes it.

Goal: <what this lane lands, in one sentence>.

Scope:
- PRs, in order: <PR 1> (fixes <registry or tracker ID>, if the row has one), <PR 2>, ...
  (batch <n>, if the plan has batches).
- One worktree per PR, on the branch and base from the PR map: <worktree, branch, base>
  per PR. A follow-up stacked on an open PR is in its own worktree from its
  first commit.
- Open PRs on the same files: <PRs, or none>.
- Not ported, if a PR is a port: code this project does not use.
- Pins <other repo> at <commit>, if a PR does, from the PR map: that repo's PRs that may
  land first, <PRs>. While one may still land, park before the draft and pre-PR checks,
  per the lanes skill's per-PR steps.

Boundaries:
- Other lanes own <functions or files, by lane>. A change there goes through the
  coordinator; a finding about amounts carries its computation, traced through the
  function that consumes the result.
- You do not publish <what: messages to the client or maintainer, comments on others' PRs>.
- Keep out of public text (code comments, commits, PR text): <what, or nothing>.

Risk tier: <tier from the plan>; it sets the review pipeline and pre-PR items.

Targeted checks: tests <targeted test command>; lint <targeted lint command>;
repeats that count as proof for a race: <number, if a PR touches one>.

Per PR, in order: read its inventory rows; TDD where the change alters behaviour: a
test that fails without the change, then the change; your review pipeline and <domain
auditors>; the draft check on the PR body; all items of the pre-PR check, its result
written to <pre-PR results file>, with the mutation self-check, overlap check,
ready-to-push check and the body re-check after an amend, per the lanes skill's per-PR
steps; each review recorded in <pre-PR results file> as it ends, before a grader starts;
publish per "Who publishes". The pre-PR check is whatever the repo's rules (its CLAUDE.md
or the like) and review gate name; read both before the first push. A flake you see in a
test your next PR runs becomes that PR's first commit; this PR names it and points to the
next.

Who publishes: <you push and open the PR | the coordinator does>, per the lanes skill's
per-PR steps: push, then the PR; a hook's prompt before a push or a post is the user's
word; what no hook asks for (waiver, push, PR, and the review request where you send it)
is one question in the AskUserQuestion dialog, not the reply text. A branch in the embargo
ledger waits for the go the ledger names.

Rules you follow, per the repo's rules: heavy runs through the lock; outside code only in
the container; the embargo ledger on every amend, push or PR; every subagent call names
its model.

Report to the coordinator: your tab id (`$HERDR_TAB_ID` in Herdr)
in your first report and after any restart; each PR opened (the PR and its commit, the
inventory rows it covers, open questions), a blocker, and any step due after a merge,
which the coordinator writes into the plan's "After a merge, do" table. Detail goes to
<results file>; the message is 5–8 lines: the file path, the new head, what needs a
decision.

Fallback: if the coordinator does not answer, send to <second recipient> or append to
<results file>.
```
