"""garbled_reasoning_early_direct_press_trigger

Guard for the failure mode where the reasoning field contains a raw object repr (e.g., '<utils.agent_infrastructure...ResponseAdapter object') rather than text. If this occurs twice in a row, or the same coordinates repeat across 3 or more tool_calls steps with no output, stop using tool_calls and switch to direct press_buttons with a chosen direction. Do not spend more than about 3 non-productive steps before switching. In the Route22 trace this would have saved roughly 22 steps.

effectiveness: high
"""
