"""unparsed_loop_bounded_direction_escape_pos_verify

Code-driven escape from an unparsed-reasoning stall. Cycles through candidate directions, presses each with a coordinate-bearing rationale, verifies position after every press, and stops as soon as the position changes or after max_tries. Does not rely on the model's reasoning output.

effectiveness: high
"""
