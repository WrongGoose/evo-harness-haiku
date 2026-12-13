"""unparsed_response_direct_move_verified

Bypasses unparsed model output. Issues direct press_buttons from a fixed priority list, checks get_game_state after each press, and stops as soon as the player position changes. Hard-capped by max_tries so it cannot loop indefinitely.

effectiveness: high
"""
