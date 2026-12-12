"""press_a_until_overworld

press_a_until_overworld. Caused a 30+ step loop in Oak's Lab because repeated A re-triggers NPC scripts when the player stands adjacent to the NPC. Add a press cap (about 6) and, if the same text repeats, switch to step_away_from_npc_loop.

effectiveness: low
"""
