# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The reasoning channel is broken (ResponseAdapter repr leak) and the player is stuck at the same coordinates. Break the loop by pressing directions to move off the current tile, verifying coordinates after each press, and returning control once movement is confirmed.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger immediately when 2 consecutive steps show a reasoning field that is a raw object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') or when the same (location, coords) persists for 3+ steps with tool_calls. Do not attempt to re-read or reason about prior reasoning text, since it is unavailable. Your only job is to emit concrete press_buttons calls. Cycle through directions in this order: the direction not yet tried from the current tile, then the perpendicular ones, then B followed by A to clear any hidden dialogue. After each press, call get_game_state and compare coords. If coords changed, return control. If not, rotate to the next direction. Never issue more than 2 consecutive calls without verifying coords. Return once coords have changed for 2 consecutive turns, or after 12 turns.
