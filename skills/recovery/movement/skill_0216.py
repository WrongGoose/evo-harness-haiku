"""bounded_direct_press_until_position_changes

When tool-call turns return no output or garbled reasoning, skip the tool calls and press a single direction directly. Repeat up to max presses, checking the position after each press and stopping once it changes. Args: dir (default RIGHT), max (default 10).

effectiveness: high
"""
