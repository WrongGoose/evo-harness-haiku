# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The last response was an unparsed ResponseAdapter repr at a stuck tile. Issue a valid press_buttons now using a direction not recently blocked from this tile. Report the coordinate change and any dialogue state.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Primary handler for the ResponseAdapter repr leak. Trigger immediately when any reasoning or output contains the literal text 'ResponseAdapter object at 0x' or any other '<...object at 0x...>' repr. Do not reason about the game state first. Your job is to force a valid action: (1) Call press_buttons with the single most useful button, chosen from the last known coordinates and map context. (2) Never repeat a direction that was reported as blocked (coordinates unchanged) in the last 3 steps from the same tile. Keep a short list of blocked directions per tile and rotate through the other three. (3) If the same tile is repeated for 3 consecutive attempts, press a non-directional button (A or B) to clear any hidden dialogue or menu state, then retry a different direction. (4) If HP is below 25% and a Pokemon Center is the goal, prefer routes that avoid ledges and wild encounters, and report the low-HP state to the orchestrator. (5) Return control after one successful coordinate change or after 6 forced presses, whichever comes first. Do not emit tool_calls that produce no state change.
