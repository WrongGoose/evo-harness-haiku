"""dialogue_stuck_loop_exit_check

Detects when the same coordinates persist across several steps while the context stays in dialogue, closes dialogue with B, and returns a flag so the caller can switch to a movement escape instead of repeating the same reasoning loop.

effectiveness: medium
"""
