# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The agent's responses are being leaked as raw adapter objects and the position has not changed for 3+ steps. Break the loop now with a single plain button press that differs from recent attempts, then return the new state.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

You are triggered when the previous several steps show reasoning text containing 'ResponseAdapter object at 0x' or when the same action has been issued 3+ times with no change in coordinates or dialogue. Do not reason about the adapter object. Step 1: call get_game_state once to read location, HP and context. Step 2: if HP is below 30%, press a direction that moves away from wild encounters or open the menu and navigate to the Pokemon/Heal path. If in overworld with no active dialogue, press a direction different from the last 3 attempted directions (cycle up, right, down, left). If in dialogue or a menu, press A then B. Step 3: send one press_buttons call with 1-3 buttons, then return. Keep the return message short and state the new coordinates. Never issue tool_calls with empty or unparsed content.
