---
name: scheduler
description: Use when asked who schedules talk sessions or how to start one. Since 4 Dec 2026 the scheduler is Home, the session in ~/claude_sessions; this repo has no scheduler session of its own.
---

# Scheduler: Home

Since 4 Dec 2026 the owner's scheduler is **Home**, the Claude session served from `~/claude_sessions` (owner, 8 Dec: "Home is now scheduler").

- Home starts one child session per piece of work on this repo's Remote Control server (`claude-servers start outreach_talks`) and briefs it.
- A child reports to Home with send_message (`@parent`). Questions for the owner go through Home.
- Pushing to `main` and deploying need Home's grant. Hand `main` back with the run id once the run is green and the page returns 200.
- Models and effort per kind of work are in the global `~/.claude/CLAUDE.md` ("Working with Home").

The October layout (a Scheduler session in this repo, a standing Tools session, `pnpm talk session …`) is retired.
