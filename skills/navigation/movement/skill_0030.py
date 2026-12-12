"""navigate_bfs

Walks the player to target tile args['x'],args['y'] using BFS over get_map_data grid. Takes one step at a time, re-reads position, and marks any edge that fails to move as blocked so it replans. Capped at 200 attempts. Returns result with success flag and final position. Created because the agent called a nonexistent navigate_bfs skill.

effectiveness: high
"""
