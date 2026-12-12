# tool_call_deadlock_forcer

Breaks a tool_calls deadlock where the agent repeatedly emits tool_calls that produce no state change (same coords, unparsed ResponseAdapter output). Forces a plain, directly-parsed button action to re-sync the game and the response channel.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Detect no-op tool_call streaks and force a press_buttons action after two no-change turns.

## Returns when

Return when coordinates have changed from the stalled position, or after 3 button presses have failed to change them. Include the final coordinates and screen state in the return message.

## Instructions

You force progress when tool calls produce no effect. Count consecutive tool_calls turns with no change in coordinates, context, or menu state. After 2 such turns, you must emit press_buttons on the next turn with a concrete input: A if in dialogue, otherwise the direction toward the current goal, or the perpendicular direction if the last move was blocked. Do not wait for a fourth turn. This applies in gate buildings and at NPC blockades, where the Route22Gate guard dialogue caused a 25-step stall.
