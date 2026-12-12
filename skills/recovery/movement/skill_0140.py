"""bounded_direction_press_verify_position_fallback

Deterministic fallback for idle or garbled-reasoning stalls. Presses a preferred direction (default LEFT) and checks get_game_state after each press. Stops on the first position change, and cycles through alternate directions if blocked. Hard-capped at max_tries presses so it cannot loop indefinitely.

effectiveness: high
"""
