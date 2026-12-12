"""garbled_reasoning_fallback_action

Garbled-reasoning fallback. Many steps in this trace had unparseable reasoning (raw ResponseAdapter strings). This fallback should trigger on those responses and issue a concrete movement (for example press_direction_verify_move) rather than repeating the same tool call.

effectiveness: medium
"""
