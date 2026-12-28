# TestPilot Claude Capstone

## Context
Reuse the existing TestPilot application as the baseline.
Baseline commit: 2a49d66.
Implement the Release Readiness Dashboard through Jira story TPC-1.

## Technology
React, TypeScript, FastAPI, SQLite, Pytest, Vitest,
Playwright and GitHub Actions.

## Engineering workflow
- Retrieve Jira requirements using Atlassian MCP.
- Delegate analysis to Architect.
- Obtain human approval before implementation.
- Delegate implementation to Developer.
- Run QA and Security reviews independently and in parallel when possible.
- Delegate CI validation to DevOps and documentation to Documentation.
- Obtain approval before creating a PR using GitHub MCP.
- Verify CI and update Jira only after approval.

## Project boundaries
- Preserve the existing application and API contracts.
- Consult AGENTS.md and existing engineering instructions where relevant.
- Use synthetic data only.
- Do not expose credentials or corporate information.
- Never modify or push to upstream.
- Never commit, push, merge or change Jira without approval.
- Never fabricate agent execution, MCP calls or test results.
- Clearly distinguish inherited Copilot work from new Claude contributions.

## Verification
Backend: .\.venv\Scripts\python.exe -m pytest backend/tests -q
Frontend: npm run typecheck, npm test, npm run build (from frontend/)
E2E: pytest (from automation/e2e/ using the project virtual environment)