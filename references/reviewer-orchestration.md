# Reviewer orchestration

Load this when a host runs subagents asynchronously, or when a verdict arrived truncated or
late. The body keeps the rules that hold everywhere; this file holds the host-dependent
mechanics.

## Mechanism: read it from the host, not from memory

- Two delivery modes. A finite surface (one-shot, cron, a job worker, a stateless request)
  may join the batch inline and return in the same turn. A background unit persists its
  result and admits model-facing delivery between host turns — a progress card can appear
  earlier than the result.
- Delivery is per dispatch unit, not necessarily per call. A host may consolidate.
- Live logs truncate tool results and summary bodies. A final summary may be trimmed too,
  with a spill path reported instead; the completion carries the child's final summary, not
  its whole conversation.

Check which mode actually ran (the returned mode/status), rather than inferring it from a
tool name.

## What the source run showed — and what it did not

Two reviewers were dispatched; they finished at about 13:33 and 13:40, and the consolidated
completion was admitted at 14:28 — roughly 48 to 55 minutes later, after the parent had
already produced a text-only closing reply.

The correction matters: not every continued turn was the model's choice. The host's
verification gate returned `verification_required` at 14:15, 14:22 and 14:36 and continued
the same turn. A text-only reply is an attempt to close, not a guarantee of release; a
prompt cannot override the host's stop gate.

The model's own errors were real and separable: five explicit sleeps totalling 711 s, eight
standalone no-op terminal calls used to "keep the turn alive", re-reading truncated
transcript fragments instead of waiting, and ten `make test` invocations, some under a
temporarily patched docs gate -- which is why those downstream passes are not clearance for
the unmodified tree. Historical counts are a record for the evidence file, not rules to
memorize.

## Rules

1. Dispatch, say in one line what is open, do the independent work that does not need the
   result, and end the turn. No sleep, no tail, no placeholder call: they defer delivery.
2. Check a child once with the host's list operation. If it is wedged, stop it and
   re-dispatch a narrower scope; waiting is not a control action.
3. Require each reviewer to write a findings file with the pinned commit and a hash, and
   read it. The summary is a self-report; verify any side effect it claims yourself.
4. A reviewer's verdict supports "a second context checked this", not `confirmed-host`.
   Confirm each finding against the code line or probe before acting on it.
5. Cancellation is not quiescence. An accepted interrupt request is not proof the worker
   joined; verify owned cleanup, or isolate outputs, before overlapping writers.
6. Disjoint scopes, one pinned commit per reviewer, an explicit output shape. When two
   reviews cover the same commit, compare finding sets before applying anything.

## Host adapter (Hermes)

Named for one implementation; keep the rules above when the host differs.

- Background delegation results are admitted between host turns; interactive sessions take
  that path, while finite CLI, cron and job-worker runs join inline.
- The verification stop gate can continue a turn after a text-only close; the model receives
  a synthetic prompt and must answer with evidence or a named blocker.
- `delegate_task` may trim a child summary and report `summary_truncated` /
  `summary_full_path`; the notification formats the final summary, not the transcript.
- The host's `list` and `stop` operations are the control actions; a child's completion is
  not proof that it joined.
- End-turn cancellation of the parent does not stop detached background units. A gateway
  stop cancels the turn and leaves them running; slash `/stop` and `/new` call the
  session's interrupt path, and explicit session closure does too. Know which control was
  applied before assuming a child stopped.
