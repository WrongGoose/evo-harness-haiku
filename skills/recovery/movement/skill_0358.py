"""unparsed_response_bounded_direction_escape_verified

When model responses are unparsed (ResponseAdapter objects) and the position is unchanged across many steps, bypass the model and cycle direction presses in a fixed order, checking player_position after each press. Stops as soon as the position changes or after a bounded number of presses. Returns moved flag, start and end positions, and press count.

effectiveness: medium
"""
