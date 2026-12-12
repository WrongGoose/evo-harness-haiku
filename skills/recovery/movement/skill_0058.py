"""no_reasoning_forced_press_fallback

When the last several steps show no button press at the same coordinates, issue a press immediately instead of more map analysis. Use the stuck breaker's suggested direction, or cycle UP/RIGHT/DOWN/LEFT. Verify with get_game_state after each press. Do not re-read the map until a press has been made.

effectiveness: high
"""
