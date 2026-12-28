import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

event = json.load(sys.stdin)
tool = event.get("tool_name", "")
hook = event.get("hook_event_name", "")
command = event.get("tool_input", {}).get("command", "")

blocked = (
    hook == "PreToolUse"
    and tool in ("Bash", "PowerShell")
    and re.search(r"\bgit(?:\.exe)?\s+push\b", command, re.I)
    and (
        re.search(r"\bupstream\b", command, re.I)
        or "manya204/testpilot-capstone" in command.lower()
    )
)

record = {
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "event": hook,
    "tool": tool,
    "decision": "blocked" if blocked else "observed",
    "source": "manual-fixture" if event.get("test_run") else "hook-event"
}

logfile = Path(__file__).parent / "audit.jsonl"

with logfile.open("a", encoding="utf-8") as f:
    f.write(json.dumps(record) + "\n")

if blocked:
    print("Policy: pushing to the original upstream repository is prohibited.", file=sys.stderr)
    sys.exit(2)

sys.exit(0)
