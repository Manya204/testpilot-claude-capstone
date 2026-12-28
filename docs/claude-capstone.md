# TestPilot - Claude Code Capstone

## Objective

Demonstrate practical Claude Code proficiency using an existing,
working software engineering application.

The original TestPilot application is reused without functional
changes. The migrated configuration was prepared manually with
ChatGPT assistance. Actual Claude-driven execution is recorded
separately.

## Migration mapping

| Copilot customization | Claude Code equivalent |
|---|---|
| Repository instructions | CLAUDE.md |
| Path-specific instructions | .claude/rules/ |
| Custom agents | .claude/agents/ |
| Agent skills | .claude/skills/ |
| Reusable prompts | .claude/commands/ |
| Tool hooks | .claude/hooks/ and settings.json |
| MCP configuration | .mcp.json |

The original Copilot configurations are archived under
docs/baseline/copilot-config/.

## Custom agents

- Orchestrator: coordinates specialized agents and approvals.
- Architect: requirement analysis and architectural decisions.
- Developer: approved implementation and regression tests.
- QA: quality validation and test execution.
- Security: independent security review.
- DevOps: CI/CD and release validation.
- Documentation: traceability and evidence maintenance.

## MCP integrations

| Server | Purpose | Discovered tools |
|---|---|---:|
| Atlassian | Jira requirement retrieval | 26 |
| GitHub | Repository, PR and CI integration | 48 |
| Playwright | Browser automation | 25 |
| TestPilot | Synthetic test management metrics | 3 |

Four connections and 102 tools were observed in the Claude
Code MCP discovery interface.

The TestPilot MCP smoke test verified tool discovery, tool
execution, resource retrieval and prompt retrieval.

This smoke test is not evidence of Claude invoking those tools.

## Hooks and permissions

PreToolUse provides a guardrail against explicit pushes to
the original upstream repository.

PostToolUse records selected tool activity without storing
tool arguments or raw responses.

Manual hook fixtures returned exit code 0 for an allowed
command and exit code 2 for a prohibited upstream push.

Both hook registrations were observed in Claude Code.
Actual runtime enforcement remains to be demonstrated.

## Baseline verification

- Frontend: 131 tests passed.
- TypeScript checking and production build succeeded.
- Browser E2E: 29 tests passed, zero failures and errors.
- GitHub Actions: baseline and Claude foundation runs succeeded.

CI evidence:

- https://github.com/Manya204/testpilot-claude-capstone/actions/runs/52239444713
- https://github.com/Manya204/testpilot-claude-capstone/actions/runs/52239454868

These checks validate the reused application baseline, not a
new Claude-generated feature.

## Responsible AI

- Preserve human approval checkpoints.
- Use synthetic test data.
- Keep credentials outside version control.
- Review generated changes and test evidence.
- Never fabricate execution results.
- Distinguish configuration, manual verification and actual
  AI-driven execution.

## Pending practical demonstrations

Claude API usage limits prevented completion of live
AI-driven execution.

- Invoke specialized subagents.
- Retrieve Jira story TPC-1 using Atlassian MCP.
- Invoke TestPilot MCP through Claude Code.
- Perform a focused Playwright MCP browser check.
- Demonstrate hook execution.
- Implement a small approved enhancement.
- Create a pull request through GitHub MCP.

These activities must be demonstrated and documented when
Claude access is available. They are not claimed as completed.