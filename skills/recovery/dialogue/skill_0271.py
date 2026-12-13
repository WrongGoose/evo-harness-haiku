"""bounded_dialogue_clear_until_overworld

When the game is in a dialogue or text state, alternate A and B presses with a bounded iteration count, re-reading game state after each press, until the text box closes. Use this when unparsed or no-output responses occur in dialogue context, instead of issuing more tool_calls without button presses.

effectiveness: medium
"""
