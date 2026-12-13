# npc_block_dialogue_loop_breaker

Detects when the agent repeatedly re-triggers the same NPC dialogue (or repeatedly presses toward a blocked tile) without coordinate change, and forces a disengage: exit dialogue with B, then sidestep to a different walkable adjacent tile and route around the NPC.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

The agent is stuck in a dialogue or blocked-movement loop at the current coordinates. Exit dialogue with B, sidestep around the blocking NPC, and resume movement toward the original goal without re-engaging the same NPC.

## Returns when

Coordinates have changed by at least 2 tiles from the loop position, context is overworld, and the blocking NPC is no longer adjacent in the intended movement direction. Also return with failure if 25 turns elapse.

## Instructions

You are triggered when the same coordinate has persisted for 6+ steps while alternating between overworld and dialogue contexts, or when the same NPC dialogue has been advanced 4+ times without the agent moving. Your goal is to break the loop, not to finish the NPC conversation.

Procedure:
1. Read current coords and context via get_game_state. If context is dialogue, press B up to 3 times to exit any text box, checking context after each press.
2. Once in overworld, identify the blocking NPC or obstacle tile in the direction the agent was trying to move. Do NOT press A toward that NPC again.
3. Choose a perpendicular or diagonal-equivalent sidestep: move one tile sideways (left/right if blocked vertically, up/down if blocked horizontally), then continue toward the original goal along a different row or column.
4. After each move, verify coords changed. If a move fails twice in the same direction, mark that direction blocked for this episode and try another.
5. Record the blocked tile and the NPC position in memory so the orchestrator does not route back through them.
6. Return as soon as the agent is 2+ tiles away from the NPC tile and coordinates have changed by at least 2 since the trigger.

Never press A more than twice in a row at the same coordinate. Never spend more than 3 consecutive presses on the same direction without coordinate change.
