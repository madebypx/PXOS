<!-- pxos:hierarchy-version 1 -->
# Hierarchical Swarm (optional)

Use only when work splits into **2+ independent fronts** or you run a fleet of agents.
A single agent stays the default. If the work is sequential, do not use this: one agent is faster and cheaper.

This document **recommends**; nothing here blocks a commit, merge or tool call.

## Roles (generic names; rename freely)

| Role | Owns | Does not |
|---|---|---|
| **Messenger** (optional) | Carries the human's order, reports quota/status | Decide scope |
| **Coordinator** | Builds one *package* per front, names and chases the front-lead, merges, reports to the human | Coordinate builders directly |
| **Front-lead** | One front, end to end. Own session with clean context. Dispatches its builders, reviews as a user would, asks for independent review, reports only closed delivery or real blockage | Open a new front; approve its own builders' work blindly |
| **Builder** | One slice, in its own branch/worktree. Talks to its front-lead only | Change contracts, add dependencies |
| **Reviewer** | Independent review before merge, with fresh context | Implement |

## Package (what the coordinator hands a front-lead)

Short. Card + criterion + evidence. Template: `.ai/hierarchy/FRONT_PACKAGE.md`.

## Rules (recommendations)

1. One front, one owner. No owner, no start.
2. "Done" means usable and proven (test, screenshot, evidence). An open PR or a green gate alone is not done.
3. A front-lead closes its own front; it does not open new ones.
4. Clean context per front-lead; write a handoff when a session or account changes.
5. Pass the package, not the whole context.
6. Whoever built it does not approve it.
7. Pending items live in one backlog; loose notes without a card do not exist.

## Return protocol

Messages between roles start with a prefix: `DONE:` `BLOCKED:` `ESCALATE:`. Format: `.ai/hierarchy/RETURN_PROTOCOL.md`.
