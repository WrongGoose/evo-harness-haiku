"""verified_sweep_stop_on_first_move

When the player position has not changed across several steps, try each cardinal direction in order, checking get_game_state after every press. Stop as soon as the position changes. Returns whether movement occurred and which directions were tried. Use this instead of re-reasoning about map geometry during a stall.

effectiveness: medium
"""
