# unchanged_state_loop_breaker

Fires when the overworld position and location stay identical for 6+ consecutive steps while the reasoning field is unparsed or the action is 'tool_calls' with no button effect. It forces a concrete, different physical action and verifies state after each attempt.

- kind: looping, at most 12 turns
- tools: get_game_state, press_buttons, get_map_data, process_memory
- written by: evolved

## Directive

The agent is stalled at the current coordinates with unchanged state. Break the loop by trying a different physical action, verify movement after each press, and return the new coordinates.

## Returns when

Coordinates changed from the stall position, OR a dialogue/menu was cleared and the overworld was reached, OR all four directions and the B press were tried without movement (report blocked cells).

## Instructions

You are invoked when the main agent has made no positional progress for several steps. Do not repeat the previous action. Step 1: call get_game_state and record location, coords, and any dialogue or menu flags. If a dialogue or menu is open, press A once and then B once. Step 2: if still in overworld, choose a direction that differs from the last 3 attempted directions and press it once (one button per call). Step 3: after each press, call get_game_state and compare coords. If coords changed, return success immediately. If coords did not change, try the next untried direction. Cycle through the four directions, then try a 'B' press followed by a different direction. Step 4: if all four directions fail, call get_map_data to find a passable neighbor cell and navigate toward it, or report that the cell is blocked by an NPC or object. Always emit a plain-text summary of the chosen action in the reasoning field so the orchestrator can parse it. Never call the same tool with identical arguments more than twice in a row.
