"""stall_unstick_direction_cycle_position_verified

For use when the agent emits unparsed or empty tool_calls while position is unchanged. Presses B once to clear any hidden dialogue or menu, then cycles UP/DOWN/LEFT/RIGHT, checking player_position after every press and exiting as soon as the position changes. Bounded by max_tries. Returns moved flag, start and end positions, and directions tried.

effectiveness: high
"""
