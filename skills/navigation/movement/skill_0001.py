"""walk_path_verified

walk_path_verified: Worked for outdoor and house routes (steps 1-5). Failed inside Oak's Lab: many moves were blocked by furniture and NPCs, and the agent kept re-issuing blocked moves. Add a per-move position check and abort or re-plan after 2 consecutive blocked moves.

effectiveness: medium
"""
