# TestPilot Claude Code Capstone

## Project context

TestPilot is an existing quality engineering and test
management platform reused from the GitHub Copilot capstone.

Baseline commit: 2a49d66.
Baseline tag: claude-baseline.

The current capstone focuses on Claude Code proficiency,
agent orchestration, MCP integrations, reusable skills,
project instructions, hooks and responsible AI workflows.

Preserve existing application functionality.
Implement new features only when explicitly approved.
Jira story TPC-1 is a future enhancement.

## Technology stack

- React and TypeScript
- Python FastAPI
- SQLite
- Pytest, Vitest and Playwright
- GitHub Actions

## Engineering workflow

1. Retrieve assigned Jira requirements through Atlassian MCP.
2. Delegate analysis to the Architect.
3. Obtain human approval.
4. Delegate approved implementation to the Developer.
5. Delegate independent QA and Security reviews.
6. Validate CI through DevOps.
7. Maintain documentation and traceability.
8. Obtain approval before external write operations.

## Project rules

- Follow AGENTS.md and applicable .claude/rules files.
- Reuse existing code, tests and architecture.
- Keep changes limited to the approved requirement.
- Use synthetic data only.
- Never expose secrets or corporate information.
- Never modify or push to upstream.
- Never commit, push, merge or update Jira without approval.
- Never fabricate tool calls, agent activity or test results.
- Distinguish inherited application functionality from new work.

## Verification

Backend from repository root:
.\.venv\Scripts\python.exe -m pytest backend/tests -q

Frontend from frontend/:
npm run typecheck
npm test
npm run build

Browser tests from automation/e2e/:
..\..\.venv\Scripts\python.exe -m pytest -v

Keep baseline evidence separate from new execution evidence.