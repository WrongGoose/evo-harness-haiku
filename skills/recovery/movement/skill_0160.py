"""direct_press_sweep_until_moved_verified

Bypasses the reasoning/tool-call pipeline when responses are empty or unparsed. Cycles through directions, pressing each one directly and checking get_game_state after every press. Stops as soon as the player position changes, with a bounded number of tries.

effectiveness: high
"""
