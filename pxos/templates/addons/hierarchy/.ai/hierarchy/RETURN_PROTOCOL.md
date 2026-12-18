<!-- pxos:hierarchy-version 1 -->
# Return protocol (DONE / BLOCKED / ESCALATE)

Builder → front-lead, and front-lead → coordinator. Recommended, not enforced.

```text
DONE: <front/slice> · <PR or commit> · evidence: <test/screenshot> · reviewed by: <name>
BLOCKED: <front/slice> · reason: <one line> · needs: <who/what unblocks>
ESCALATE: <front/slice> · decision needed: <one line> · options: <A | B> · recommendation: <A or B>
```

- `DONE` means usable and proven, not just "PR opened".
- `BLOCKED` names who can unblock. A front-lead retries or reroutes before escalating.
- `ESCALATE` is for scope or contract changes only the level above can decide.
