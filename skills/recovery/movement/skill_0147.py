"""stall_trigger_after_empty_tool_responses

Trigger rule: if two consecutive steps show the same coords and return no usable tool output, stop calling tools. Issue one direct press toward the intended target tile, then verify coords. Repeat until the target is reached or a press fails to move the player. Prevents the 15-20-step per-tile stalls seen on Route22.

effectiveness: high
"""
