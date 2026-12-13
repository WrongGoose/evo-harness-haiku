"""same_coord_no_output_escalate_to_stall_breaker

Trigger rule: if the same coordinates appear across 5+ consecutive steps and the reasoning is unparsed or no-op, stop issuing free-form tool calls and invoke npc_blocked_position_stall_breaker_bounded directly with the current position as the baseline. Avoids the long unparsed tool-call loop seen at ViridianCity (17,10).

effectiveness: medium
"""
