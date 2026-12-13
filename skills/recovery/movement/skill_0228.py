"""direct_press_walk_verified_bounded

Bypasses the non-executing tool_calls path by calling press_buttons directly in one direction. Verifies position after each press, stops when the position changes as expected or the step limit is reached, and returns the start, end, and move count. Use when tool_calls returns no output (ResponseAdapter objects) or the agent is looping on the same tiles.

effectiveness: high
"""
