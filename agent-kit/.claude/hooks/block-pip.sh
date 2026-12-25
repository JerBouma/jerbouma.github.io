#!/bin/bash
COMMAND=$(python3 -c 'import json, sys; print(json.load(sys.stdin)["tool_input"]["command"])') || exit 2
if echo "$COMMAND" | grep -qE '(^|[;&|[:space:]])pip3?[[:space:]]+install'; then
  echo "Blocked: use 'uv add <package>' instead of pip install." >&2
  exit 2
fi
exit 0
