#!/usr/bin/env python
"""PreToolUse hook for the Agent tool: give every general-purpose subagent a model.

Without this, a subagent started with no `model` inherits the main session's
model (often the most expensive tier). The hook classifies the brief with
router.route() and sets `model` on the call. It never changes a call that
already names a model, a fork (which ignores `model`), or a named agent type
(its own definition picks the model). Any error leaves the call untouched.
"""
import json
import os
import sys

ROUTED_TYPES = {"", "general-purpose", "claude"}


def main():
    data = json.load(sys.stdin)
    if data.get("tool_name") not in ("Agent", "Task"):
        return
    tool_input = data.get("tool_input") or {}
    if tool_input.get("model"):
        return
    if (tool_input.get("subagent_type") or "") not in ROUTED_TYPES:
        return
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from router import route

    brief = "%s\n%s" % (tool_input.get("description", ""), tool_input.get("prompt", ""))
    choice = route(brief)
    model = choice["model"]
    updated = dict(tool_input, model=model)
    reason = "router: %s (%s)" % (model, choice.get("reason", ""))
    json.dump(
        {
            "systemMessage": "Subagent routed to %s" % model,
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecisionReason": reason,
                "updatedInput": updated,
            },
        },
        sys.stdout,
    )


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
