"""bounded_direct_escape_sweep_pos_verify_exit

When the agent is stuck on the same tile and tool_calls output is malformed or no-op, bypass planning and directly press a fixed sequence of directions. After each press, read the game state and stop as soon as the position changes. Hard cap on total presses prevents an infinite loop. Returns the start and end position and the directions tried.

effectiveness: medium
"""
