"""garbled_reasoning_stall_trigger

Trigger rule: if the reasoning field is not readable text (for example it contains a raw object repr such as '<utils.agent_infrastructure...>') or the same coordinates repeat for 3 or more consecutive steps, do not wait for better reasoning. Immediately run stall_sweep_until_position_changes_auto, then resume normal navigation once the position changes. Ledge tiles that block upward movement should be treated as impassable from the south.

effectiveness: high
"""
