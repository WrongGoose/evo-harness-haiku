"""bounded_code_unstick_sweep_no_reasoning

Code-only unstick. Records the start position, then cycles through a list of directions with press_buttons, checking position after each press. It stops as soon as the position changes or after max_attempts. It does not rely on model reasoning, which avoids the garbled-reasoning stall seen at Route22 (9,14).

effectiveness: high
"""
