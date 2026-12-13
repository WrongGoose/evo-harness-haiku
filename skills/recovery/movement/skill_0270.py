"""unparsed_loop_forced_press_until_moved_bounded

Breaks an unparsed-reasoning tool-call loop where the player position is not changing. Records the start position, then cycles direct button presses (UP, RIGHT, LEFT, DOWN) with a hard cap of 4 presses, checking get_game_state after each press and stopping as soon as the position changes. Does not depend on parsing the agent's reasoning.

effectiveness: high
"""
