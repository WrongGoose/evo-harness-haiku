"""recover_from_non_text_response

When the model response is a non-text object (e.g. ResponseAdapter repr) and no action is produced for several steps, stop reasoning about the map. Call get_game_state to confirm location and context, then issue a single safe press (B to clear any hidden menu, then a directional press toward the last planned direction). Resume planning only after a real action returns a changed state.

effectiveness: medium
"""
