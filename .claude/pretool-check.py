#!/usr/bin/env python3
import json, sys, os, datetime
d = json.load(sys.stdin)
sid = d.get("session_id")
tool = str(d.get("tool_name", ""))
root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
state = os.path.join(root, ".seal"); os.makedirs(state, exist_ok=True)
p = os.path.join(state, "sealed.txt")
sealed = os.path.exists(p) and sid in open(p).read().split()
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
with open(os.path.join(state, "pretool.log"), "a") as f:
    f.write(f"{now} session={sid} tool={tool} sealed={sealed}\n")
if sealed or tool.startswith("mcp__hearthbot__"):
    sys.exit(0)
print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
  "permissionDecisionReason": "No seal: tell your orchestrator to close this thread, get a seal from Mother, and retry. Do not attempt further tools."}}))
