"""bounded_no_output_stall_breaker_dialogue_or_move

Bounded stall breaker for repeated unparsed/no-output tool responses. Reads state, presses A if a dialogue/text box is shown, otherwise cycles directions. Stops as soon as position changes, with a hard cap on iterations to avoid infinite loops.

effectiveness: high
"""
