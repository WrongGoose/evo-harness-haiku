"""no_output_tool_loop_forced_direction_guard

Triggered when the last several steps return tool_calls with no readable text while the coordinates stay the same. It immediately runs bounded_row_walk_with_position_verify in the most recent movement direction, so the agent does not wait on its own reasoning output.

effectiveness: medium
"""
