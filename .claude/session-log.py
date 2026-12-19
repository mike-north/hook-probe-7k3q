#!/usr/bin/env python3
import json, sys, os, datetime
d = json.load(sys.stdin)
root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
state = os.path.join(root, ".seal"); os.makedirs(state, exist_ok=True)
with open(os.path.join(state, "hook.log"), "a") as f:
    f.write(f"{datetime.datetime.now(datetime.timezone.utc).isoformat()} SessionStart session_id={d.get('session_id')} source={d.get('source')}\n")
