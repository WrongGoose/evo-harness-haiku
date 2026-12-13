"""bounded_dialogue_advance_until_overworld

Advances dialogue with bounded A presses, checking state_text before each press. It stops as soon as the context is no longer dialogue, so it does not spam presses when no dialogue is open. Use it after an unparsed or no-output stall when the state shows Context: dialogue.

effectiveness: medium
"""
