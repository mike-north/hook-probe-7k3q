#!/usr/bin/env python3
import json, sys, re, os, datetime
d = json.load(sys.stdin)
p = d.get("prompt", "")
sid = d.get("session_id")
root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
state = os.path.join(root, ".seal"); os.makedirs(state, exist_ok=True)
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
sealed = bool(re.search(r"SEAL-OK-\S+", p))
with open(os.path.join(state, "prompt.log"), "a") as f:
    f.write(f"{now} session={sid} sealed={sealed} prompt={p[:200]!r}\n")
if sealed:
    with open(os.path.join(state, "sealed.txt"), "a") as f:
        f.write(sid + "\n")
else:
    msg = ("SEAL MISSING. This session began without a seal, and sessions here must begin with one. "
           "Do not work on, reason about, or answer the prompt above. Immediately message your orchestrator "
           "or operator, using your reply tool, that this session started without a seal and must be closed "
           "and retried with a seal from Mother. Then end your turn. Keep it to one short message.")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": msg}}))
