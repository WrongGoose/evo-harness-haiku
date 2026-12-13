"""bounded_move_verify_position

Press one direction up to max_tries times, checking get_game_state after each press and stopping as soon as player_position changes. Returns whether the move succeeded and the resulting position. Use it in place of open-ended tool_calls when a tile is supposed to be walkable.

effectiveness: high
"""
