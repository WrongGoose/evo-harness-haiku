"""same_position_stall_detect_then_escape_harness_note

Trigger rule: if get_game_state reports the same location and coords for 10+ consecutive steps while reasoning is unparsed, run the B-then-direction breaker. If it still fails after one pass, alternate B with START and A to clear menus and text, then retry. Escalation is bounded so the agent does not loop indefinitely.

effectiveness: medium
"""
