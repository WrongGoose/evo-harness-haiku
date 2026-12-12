"""blocked_direction_memory_no_repeat

After a press that leaves coordinates unchanged, record that direction as blocked at the current tile and never press it again from that tile without new evidence. Move on to the next candidate direction immediately, with no re-analysis between presses.

effectiveness: high
"""
