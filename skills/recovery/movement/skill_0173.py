"""no_output_bounded_unstick_verified_inline

When tool_calls return no usable reasoning for several steps, directly press cycling directions and verify position via get_game_state after each press. Stops as soon as the position changes or after max_tries. Returns moved flag, directions tried, and final position.

effectiveness: high
"""
