"""forced_press_on_garbled_response

When the model response is unparsed (reasoning shows a raw object repr) or the same position repeats for 3+ consecutive steps with no press issued, immediately issue one press in the direction of the current plan (default DOWN then LEFT then RIGHT) and verify position change. Prevents long runs of no-action steps. Args: preferred (list of direction names, optional).

effectiveness: medium
"""
