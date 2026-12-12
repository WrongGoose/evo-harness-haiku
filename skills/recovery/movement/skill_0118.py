"""idle_tool_loop_detect_and_force_unstick

Trigger condition for the forced sweep: if the same coordinates repeat across 6+ consecutive steps with no press_buttons action, call forced_unstick_direction_sweep_verified immediately. Prefer the sweep order that moves away from the last blocked direction and toward the target (e.g. UP first on Route22 when heading to Viridian). Do not wait for reasoning to recover.

effectiveness: medium
"""
