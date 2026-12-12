"""clear_dialogue_before_move

Before any movement, repeatedly press A until the game context is overworld (no open dialogue box), with a step cap. Returns the final location, position, and whether control was regained. Prevents directional presses from being silently swallowed by open text.

effectiveness: high
"""
