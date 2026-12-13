"""bounded_position_change_unstick

Tries a fixed cycle of directions (default UP, RIGHT, DOWN, LEFT), checking player_position after each press. Stops as soon as the position changes or after max_tries presses. Returns whether movement occurred, the start position, and the tries used. Intended for stalls where the agent repeats tool calls without moving.

effectiveness: medium
"""
