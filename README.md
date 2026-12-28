# TestPilot - Claude Code Capstone

TestPilot is an AI-assisted quality engineering and test
management platform.

This capstone demonstrates the migration of an existing
working application to a Claude Code development workflow.

## Capstone objectives

- Claude Code project instructions
- Path-specific engineering rules
- Specialized agents and subagent orchestration
- Reusable skills and slash commands
- MCP server integrations
- Lifecycle hooks and human approval controls
- AI-assisted testing and security review
- GitHub Actions CI/CD and responsible AI practices

## Application features

The existing application is reused without functional changes.

- Authentication and role-based access control
- Requirement management and traceability
- Test case management
- Test execution history
- Defect tracking
- Quality dashboard
- CSV reporting
- User administration

## Technology stack

| Component | Technology |
|---|---|
| Frontend | React, TypeScript, Vite |
| Backend | Python, FastAPI |
| Database | SQLite |
| Testing | Pytest, Vitest, Playwright |
| Automation | GitHub Actions |
| AI workflow | Claude Code |

## Claude Code configuration

| Path | Purpose |
|---|---|
| CLAUDE.md | Project instructions |
| .claude/agents/ | Seven specialized agents |
| .claude/rules/ | Engineering standards |
| .claude/skills/ | Reusable requirement analysis |
| .claude/commands/ | Engineering workflow command |
| .claude/hooks/ | Tool lifecycle hooks |
| .claude/settings.json | Permissions and hook registration |
| .mcp.json | Project MCP integrations |

## MCP servers

- Atlassian: Jira integration
- GitHub: repository and pull request integration
- Playwright: browser automation
- TestPilot: synthetic execution metrics

All four servers were connected and their tools discovered.

## Application setup

The application setup is unchanged from the original baseline.

See the [baseline setup instructions](https://github.com/Manya204/testpilot-claude-capstone/blob/claude-baseline/README.md#local-setup-and-login-quick-path).

## Verification

- Frontend tests: 131 passed.
- Browser E2E tests: 29 passed.
- Baseline and Claude foundation CI runs: successful.

## Documentation

- [Claude Code capstone](docs/claude-capstone.md)
- [Architecture](docs/architecture.md)
- [API specification](docs/api-specification.md)
- [Database schema](docs/database-schema.md)
- [Test strategy](docs/test-strategy.md)
- [Historical Copilot capstone](docs/gh-300-capstone.md)

Original application baseline: claude-baseline (2a49d66).
