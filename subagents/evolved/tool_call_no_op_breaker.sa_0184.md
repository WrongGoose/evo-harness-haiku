# tool_call_no_op_breaker

Detects when the orchestrator emits tool_calls or non-actionable steps that do not change game state (same coords, same context) for several consecutive steps, and forces a concrete, verified button input sequence to break the no-op cycle.

- kind: looping, at most 12 turns
- tools: get_game_state, press_buttons, process_trajectory_history, get_map_data
- written by: evolved

## Directive

The agent has been stuck at ViridianCity (17,10) with no position change for several steps. Clear any hidden dialogue or menu, then break the no-op cycle with a real button input and verify the coordinate change. Route around the NPC to the north.

## Returns when

Position changed from the stuck tile by at least 1 tile, OR 12 turns elapsed. Report the input sequence that worked or the full list of failed inputs.

## Instructions

You are triggered when the agent has produced 3 or more consecutive steps with the same Location and Coords and no press_buttons input that changed the position (including tool_calls steps that did not result in movement). Your job is to break the no-op cycle by issuing real button inputs and verifying them.

Procedure:
1. Call get_game_state once to confirm current Location, Coords, and Context (overworld vs. dialogue vs. battle vs. menu). If Context is dialogue or menu, press B and then A to clear it before anything else.
2. Do NOT emit another tool_call without an accompanying press_buttons input. Every turn must end in a press_buttons call.
3. Try the blocked-direction escape in this order, checking coords after each single input: (a) press B to clear any hidden menu; (b) move to a currently open adjacent tile (choose the direction with no visible NPC or wall, preferring a sideways move); (c) if an NPC is directly in the desired direction, face it and press A once to trigger dialogue, then press B to exit; (d) after any successful move, step two tiles in the intended direction of the route.
4. Never repeat the same single press_buttons input more than twice in a row without a coordinate change. If the position does not change after 2 identical inputs, switch to a different direction or interaction.
5. Report back: the coords before and after, the input that worked, and whether the agent's previous intended route is still viable.

Return when the position has changed by at least 1 tile, or after 12 turns with a report of what failed.
