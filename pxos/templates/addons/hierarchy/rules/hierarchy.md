# PXOS Hierarchical Swarm — Optional Rules
<!-- pxos:version 2.8.0 -->

Applies only when this workspace opted in (`pxos add hierarchy`). Recommendations only; nothing is enforced.

- Use the hierarchy only when work splits into 2+ independent fronts. Sequential work: one agent.
- Roles: coordinator (packages, merges, reports), front-lead (owns one front, dispatches builders, reviews as a user), builder (one slice, isolated branch), reviewer (independent).
- Hand a front-lead a short package (card + criterion + evidence): `.ai/hierarchy/FRONT_PACKAGE.md`.
- Report with `DONE:` / `BLOCKED:` / `ESCALATE:`: `.ai/hierarchy/RETURN_PROTOCOL.md`.
- "Done" = usable and proven. Whoever built it does not approve it.
- Full description: `.ai/hierarchy/HIERARCHY.md`.
