"""npc_blocked_dialogue_clear_then_bounded_sweep

When the agent is stalled next to an NPC (same coords for many steps, context dialogue or overworld), clear any dialogue with B, then try bounded single-step presses in alternative directions, checking position after each press. Stops as soon as the position changes. Designed for Viridian-style NPC blockages where the agent repeatedly presses A or calls tools without moving.

effectiveness: medium
"""
