# same_coord_stall_watchdog

Looping watchdog that activates when the player's coordinates and location are unchanged across 3+ consecutive actions. It diagnoses the cause (hidden dialogue, menu, NPC block, wall, or a repeated input that does nothing), applies a different escape input each time, and escalates to replanning if the position still does not change.

- kind: looping, at most 30 turns
- tools: get_game_state, press_buttons, process_trajectory_history, replan_objectives, complete_direct_objective, get_map_data
- written by: evolved

## Directive

Monitor same-coordinate streaks, including tool-call-only turns. At 8 consecutive same-coordinate steps, force a concrete button press via the appropriate escalation subagent.

## Returns when

Return when Coords change from the stalled position (stall resolved, hand back to the orchestrator with the new position), or after 6 failed distinct inputs (escalated via replan_objectives).

## Instructions

Trigger when the agent has been at the same coordinates for 8 or more consecutive steps, even if the agent is issuing tool_calls rather than press_buttons. Counting only movement attempts is insufficient because the agent can loop on analysis without pressing anything. On trigger, delegate to npc_blocker_resolver when the blocked tile is occupied by an NPC, or to action_forcing_guard otherwise. Do not allow another reasoning-only turn at the stalled position.
