"""detect_unparsed_reasoning_loop

detect_unparsed_reasoning_loop did not break a 50-step unparsed tool_call stall at ViridianCity (19,10)/(20,10). Detection should trigger a bounded position-verified exit (see bounded_unparsed_stall_direction_cycle_verified) after a small fixed count of unchanged-position steps, not after a long run.

effectiveness: low
"""
