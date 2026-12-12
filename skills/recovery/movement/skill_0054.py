"""no_idle_tool_call_guard

Guard against idle tool-call steps. Trajectory shows runs of 4 to 9 consecutive tool_calls steps with no position change and unreadable reasoning, which wasted steps. When a tool_calls step does not change position, the next action must be a concrete directional press (or the verified_direction_walk_bounded skill), not another idle call.

effectiveness: medium
"""
