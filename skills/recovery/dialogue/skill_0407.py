"""dialogue_drain_then_reposition

When the context is 'dialogue', presses A or B a bounded number of times until the context returns to 'overworld', then reports the position. Prevents the agent from repeatedly issuing tool calls while an NPC message is still open, which was the main source of the Viridian no-op loop.

effectiveness: medium
"""
