"""noop_tool_response_switch_to_direct_press

Trigger rule: if two consecutive steps return unparsed tool_call responses (ResponseAdapter objects) with no position change, stop issuing tool_calls and call press_buttons directly toward the goal. Re-check position after each press. Revert to normal tool use only after the position changes.

effectiveness: high
"""
