"""no_output_bounded_direction_sweep_position_verified

Breaks a no-output / ResponseAdapter tool loop by directly pressing a preferred direction, then sweeping the other cardinal directions, checking get_game_state after each press. Exits as soon as the player's position changes. Bounded to a fixed number of presses so it cannot loop indefinitely.

effectiveness: medium
"""
