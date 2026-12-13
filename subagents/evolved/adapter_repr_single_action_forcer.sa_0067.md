# adapter_repr_single_action_forcer

Fires immediately when the previous turn's reasoning is an unparsed ResponseAdapter repr or when 3+ consecutive turns produce no press_buttons call at the same coordinates. Issues exactly one concrete press_buttons input to break the loop and returns control.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Force single-action input while the response adapter is leaking. Confirm each move via Coords before continuing.

## Returns when

Return after one press_buttons call, reporting the button pressed and the new coordinates. If the coordinates changed, return success; if not, return that the direction is blocked.

## Instructions

When the orchestrator's tool_calls return an unparsed response adapter object instead of text, do not continue batching tool_calls. Switch to press_buttons with exactly one button per call and verify the Coords shown in the next state after each call. Batch size must be 1 until a movement succeeds, then you may resume a batch of up to 4 same-direction presses. Stop batching entirely when the same Coords repeats across 3 calls. Note in your reasoning which direction was attempted and whether the Coords changed, so the trajectory stays human-readable.
