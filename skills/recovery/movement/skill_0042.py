"""forced_press_on_garbled_response

Forced press fallback for garbled responses. In this trajectory, roughly 25 consecutive tool-call steps returned unparsed responses during a battle, so this fallback should trigger sooner (after 2-3 garbled steps) and be paired with a concrete battle action.

effectiveness: medium
"""
