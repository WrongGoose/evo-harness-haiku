"""bounded_direction_sweep_until_moved_code

Cycles through candidate directions with a hard press cap, checking get_game_state after each press and stopping on the first position change. Prevents idle tool-call loops by always issuing a real press.

effectiveness: high
"""
