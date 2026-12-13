# dialogue_loop_breaker

Breaks out of dialogue or text-box loops where the orchestrator's tool calls are not advancing the game. Sends raw button presses only.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Break A-press dialogue loops with an NPC. After 4 consecutive A presses with no progress, stop interacting with that NPC and hand off to the sidestep planner.

## Returns when

Context is not 'dialogue' for two consecutive get_game_state checks, OR 30 turns elapsed (report stuck).

## Instructions

Improved loop breaker for dialogue. Trigger when the context flips between dialogue and overworld 3+ times at the same coordinates, or when A is pressed 4+ times with no coordinate change and no new text. On trigger: stop pressing A. Press B once to exit any menu, then check whether the NPC is still adjacent. If the NPC is still adjacent and dialogue repeats, do not talk to it again. Hand off to npc_blocker_sidestep_planner. Do not return control to the orchestrator while the same NPC dialogue is repeating.
