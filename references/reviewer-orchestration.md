# Reviewer orchestration

How to dispatch an independent reviewer and read what comes back. Load this when the host
runs subagents asynchronously, or when a review verdict arrived truncated or late.

## Mechanism (verify it in your host, not from memory)

In Hermes, a background `delegate_task` returns a handle immediately, and the consolidated
result is injected as a new message **only after the parent ends a turn** — a reply with no
tool call. The dispatch payload says exactly that ("Results are delivered only after you
END YOUR TURN"), and the notification is one `[ASYNC DELEGATION BATCH COMPLETE — id]`
message per dispatch unit by default. An interactive session takes this path; finite surfaces
(one-shot `-q`, cron, a Kanban worker, a stateless HTTP request) run the batch
synchronously and return it in the same turn, so the rule below applies only to the
background path. The tool-use enforcement block asks every turn to either make progress
with tools or deliver a final result; a status line is the second case, so leaving out the
tool call is compliant.

The live transcript files are for watching a child work, not for waiting on it. Their tool
results and summary bodies are truncated at the source; a findings table re-grepped from
one is a partial copy of a report you will receive in full.

## The observed failure

Two reviewers were dispatched at 13:27:40. They finished at 13:33:32 and 13:40:03. The
parent spent the next 14 minutes on 24 assistant turns — eight of them sleeping and tailing
both transcripts (711 s of explicit `sleep`), sixteen of them no-op calls — read truncated
fragments of each verdict, and produced the text-only reply that ended the run at 14:28:15.
The consolidated completion message arrived one second later, 48 minutes after the children
had finished. The review was then read again from that message and the same nits applied a
second time; later `make test` runs repeated a tree that had not changed — ten invocations
over four tree states, with the docs gate patched and reverted eight times.

Every step of that is a model decision, not a host requirement: the no-op tool calls
(`true`, `echo stop`, `printf 'noop'`) used to "keep the turn alive" are precisely what
deferred the result. The host behaviours that made it costly — delivery gated on turn end,
truncated transcripts, one message per dispatch unit — are real and worth knowing; the reaction to
them was the error.

## Rules

1. Dispatch, say in one line what is open, end the turn. No sleep, no tail, no placeholder
   call.
2. To check a child, call `list` once. If it is wedged, `stop` it and re-dispatch a narrower
   scope; waiting is not a control action.
3. Treat the completion message as the verdict. Require each reviewer to write its findings
   to a named file, because the transcript cannot be relied on for full text.
4. A reviewer's summary is a self-report. Verify any side effect it claims (commit, URL,
   file) yourself, and confirm each finding against the code line or probe before acting.
   Findings are hypotheses in the same sense as the author's claims.
5. Give each reviewer a disjoint scope, a pinned commit, a read-only tree, and an explicit
   output shape. An unbounded "review this change" child stalls or returns nothing.
6. When two reviews cover the same commit, compare their finding sets before applying
   anything; duplicate nits are one change, not two.

## What the evidence supports

A reviewer's verdict supports "this line of reasoning was checked by a second context"; it
does not by itself support `confirmed-host`. Record the reviewer's evidence class with the
finding, and promote only what you or a probe reproduced.
