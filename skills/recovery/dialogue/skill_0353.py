"""garbled_reasoning_reorient_then_act

When reasoning output is unparseable or the agent reports losing track of earlier steps, stop the stall loop: read the current game state and map data, identify the nearest blocking object or NPC in the intended direction, and take one bounded concrete action (talk to NPC or move one tile) before re-planning. Prevents tens of identical no-progress tool calls.

effectiveness: medium
"""
