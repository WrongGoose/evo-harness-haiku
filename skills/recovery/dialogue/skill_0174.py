"""low_hp_stop_idle_and_act_directly

If HP is critically low and the last 3+ steps produced no text or no position change, stop deliberating. Send one concrete press in a direction that was not blocked, verify with get_game_state, and repeat. Do not issue additional tool calls without a button press.

effectiveness: medium
"""
