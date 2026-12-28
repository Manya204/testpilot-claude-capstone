---
name: requirement-analysis
description: Analyze a Jira user story, identify acceptance criteria gaps and prepare a traceable implementation plan.
---

Analyze Jira issue $ARGUMENTS.

1. Retrieve the issue using Atlassian MCP.
2. Identify functional and non-functional requirements.
3. Identify missing or ambiguous acceptance criteria.
4. Review relevant architecture and API contracts.
5. Recommend positive, negative and boundary tests.
6. Produce a requirement-to-test traceability summary.
7. Request human approval before implementation.

Stop and report the blocker if MCP retrieval fails.
Never fabricate Jira content.