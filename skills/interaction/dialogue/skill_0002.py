"""advance_dialogue

Presses A to advance text while the game context is 'dialogue', up to a max count, and stops as soon as context returns to 'overworld'. Use it instead of ad-hoc A presses so the agent does not keep pressing A after the text has closed. If the state has no 'context' field, it will press up to max times.

effectiveness: medium
"""
