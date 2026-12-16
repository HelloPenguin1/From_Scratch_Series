# Day One, collapsed: 6 tasks → 3 artifacts

16 Dec 2026. You do not have six separate builds today. You have three, and
treating them as six is how the day turns into shallow, rushed code.

| Artifact | Tasks it closes | Timebox |
|---|---|---|
| 1. Agent loop + tool-calling engine | Dec 15 Build 1 + Dec 16 Build 1 | 90–120 min |
| 2. One sampling module | Dec 15 Build 2 + Dec 16 Build 2 | 45 min |
| 3. Two revision checks | BPE + NumPy softmax | 30 min total |

If time runs short, artifact 1 alone, done properly, is a real day one.
Artifacts 2 and 3 cascade at the 10 PM check-in. Do not invert that priority:
the agent loop is the interview asset; sampling is supporting material.

---

## Artifact 1 — Agent loop + tool-calling engine

No framework. No real LLM required: the model is an injected callable, so the
loop is deterministic and testable. That separation — *the loop is your code,
the model is a dependency* — is the point you will make in interviews.

### Contract to implement

- **Tool registry:** name → {description, JSON Schema for arguments, callable,
  side-effecting flag}. Registering a duplicate name is an error.
- **Validation before dispatch:** arguments are checked against the schema
  (required fields, types, no unexpected fields if you set
  `additionalProperties: false`). Invalid arguments never reach the callable.
- **Loop:** send messages + tool definitions to the model callable → if the
  response has no tool calls, that is the final answer → otherwise execute
  each call, append one tool-result message per call (matched by call id),
  and repeat.
- **Parallel calls:** multiple tool calls in one turn all execute; results go
  back in the same order the calls arrived, each tagged with its call id.
- **Errors are observations, not crashes:** unknown tool, invalid arguments,
  and a callable raising an exception each produce a tool-result with an
  error payload the model can react to. The loop itself does not raise for
  these.
- **Permission gate:** a side-effecting tool does not run without an explicit
  approval callback returning true. Denial is also returned as an observation.
- **Stopping, explicitly:** every run ends with exactly one stop reason —
  `final_answer`, `max_steps`, `timeout`, `budget_exceeded`, or `model_error`.
  No silent exits, no infinite loops.
- **Trace:** each step records step index, model response summary, tool calls
  (name, arguments), results or errors, latency, and cumulative token/cost
  estimate if the model reports usage. The trace is returned with the result,
  not just printed.

### Fake-LLM test scenarios (write these before the loop)

Script a fake model that returns a fixed sequence of responses. Assert on the
final answer, the stop reason, the messages the fake received, and the trace.

1. **Happy path:** one tool call, then a final answer using its result.
2. **No tools needed:** model answers immediately; zero dispatches.
3. **Parallel calls:** two calls in one turn; both run; results ordered and
   id-matched.
4. **Unknown tool:** model hallucinates a tool name; loop returns an error
   observation and continues to a final answer.
5. **Invalid arguments:** missing required field / wrong type; callable is
   provably never invoked (assert with a counter); error observation returned.
6. **Tool raises:** exception becomes an error observation, loop survives.
7. **Permission denied:** side-effecting tool, approval callback returns
   false; callable never runs; denial is observable to the model.
8. **Max steps:** model calls tools forever; loop stops at the limit with
   `max_steps`, trace length equals the limit.
9. **Budget:** fake reports usage each turn; loop stops with
   `budget_exceeded` before exceeding the cap by more than one turn.
10. **Model error:** model callable raises / returns malformed output; stop
    reason is `model_error`, and the partial trace is still returned.

Done = all ten pass, plus a README paragraph answering, in your own words:
*Why is the model not the agent? Where does state live between steps? What
breaks first when tools have side effects, and how does your design contain
it?* If you cannot write that paragraph, the build is not done even if the
tests pass.

### Interview traps this design pre-empts

- "Why not just a deterministic workflow?" — you should be able to say when a
  workflow beats an agent, not only how to build the agent.
- Native structured tool calling vs parsing Thought/Action text: implement
  the structured version; know ReAct as history, not as your parser.
- Retries: a tool that timed out may or may not have executed. Idempotency
  keys for side-effecting tools is the correct next layer — name it even if
  you do not build it today.

---

## Artifact 2 — One sampling module

Greedy, temperature, top-k, and top-p are one function with options, not four
builds. Invariants to assert:

- Output probabilities renormalize to 1 after any filtering.
- `k = 1` equals greedy; temperature → 0 approaches greedy; temperature = 1
  leaves the distribution unchanged.
- Top-p keeps the smallest set whose cumulative probability reaches `p`,
  including the token that crosses the threshold.
- Filtering order is explicit and documented (temperature, then top-k/top-p,
  then renormalize) — and you can defend why.
- Seeded RNG makes sampling reproducible in tests; assert distribution
  properties, not single draws.

## Artifact 3 — Revision checks (30 min, no re-reading tutorials)

- **Softmax:** 1D and batched 2D; rows sum to 1; `softmax([1000, 1001, 1002])`
  is finite; adding a constant to all logits changes nothing.
- **BPE:** `decode(encode(text)) == text` including Unicode; merges apply in
  learned rank order, not frequency order at encode time.

If either check fails, that is the revision — fix the gap, note it, move on.

---

## Reporting at 10 PM

Report by artifact, not by task list: e.g. "Artifact 1 done, tests 1–10 pass;
artifact 2 partial, top-p edge case open; artifact 3 not started." I will map
that back onto the six reminders and cascade only what is genuinely unfinished.
