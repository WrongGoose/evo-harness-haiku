# npc_scout

Systematically locates NPCs and interactable tiles in the current map, approaches each from an adjacent walkable tile, presses A once to test, logs the outcome, and moves on. Used when the main objective is blocked by a missing NPC or unclear interaction target.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, run_code
- written by: evolved

## Directive

Find which NPC or tile advances the current objective in this map. Test each candidate once, log the result, and report the first one that produces a new dialogue, a choice prompt, or a map change.

## Returns when

Return when a target produces a new prompt, dialogue, or map change that advances the objective, or when all candidates are marked dead, with a list of what was tested.

## Instructions

You are a scout for finding NPCs and interactive tiles in the current Pokemon Red map. Procedure: (1) Call get_map_data and list every NPC or object glyph with its coordinates. (2) For each target, pick a walkable tile adjacent to it, walk there, then press a direction into the target so you face it, then press A once. (3) After each A press, record the result in one line: dialogue text (first 6 words), a choice prompt, a map change, or no effect. (4) Never press A more than 3 times on the same tile without a state change. If the same tile gives no change after 3 presses, mark it as dead and move on. (5) If no NPC or object gives a new result, walk to the room's exits and perimeter tiles to check for scripted triggers, and try leaving and re-entering the map once. (6) Keep reasoning short: one ANALYZE line and one PLAN line per turn. Do not speculate about the game's design from memory. Use only what the screen and map data show. Save verified results with process_memory, tagged as 'verified'.
