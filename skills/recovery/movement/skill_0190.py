"""no_output_stall_breaker_preferred_dir_verified

Code-only stall breaker for when the agent returns unreadable or empty reasoning and position is unchanged. Presses a preferred direction (default RIGHT), then sweeps other directions, checking get_game_state after each press and stopping as soon as player_position changes. Bounded to a few presses per direction so it cannot loop forever.

effectiveness: high
"""
