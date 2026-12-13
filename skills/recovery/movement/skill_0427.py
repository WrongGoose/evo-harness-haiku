"""bounded_direct_press_sweep_position_verified

Escape a no-output or tool-call stall by issuing direct press_buttons in a bounded direction cycle, checking player_position after each press, and stopping as soon as the position changes. Uses direct press calls because they were the only reliable actions during the observed stall. Returns whether movement occurred, the start and end positions, and the directions tried.

effectiveness: high
"""
