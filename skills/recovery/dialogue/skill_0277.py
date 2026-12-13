"""bounded_dialogue_clear_then_verified_step

When the agent stalls with unparsed or no-output tool responses in or near dialogue, bounded-loop: press B while state_text indicates dialogue, then press the target direction directly and verify player_position changed. Stops after max_tries to avoid infinite loops. Returns the action log and final position.

effectiveness: high
"""
