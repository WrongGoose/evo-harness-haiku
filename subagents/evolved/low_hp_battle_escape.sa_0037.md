# low_hp_battle_escape

Decides between fleeing, healing, and fighting when the player's lead Pokemon HP is critically low in a wild battle.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

HP is critically low (3/24 observed on Route22 at (3,14)). Heal before any other movement. Do not attempt the blocked upward direction again from this tile.

## Returns when

Battle ended (won, fled, or whiteout) or the overworld is visible again.

## Instructions

Trigger rule: if current HP is 25% or less of max HP and no battle is active, stop all navigation and move to the nearest Pokemon Center or heal source before any other goal. Do not rely on the movement preview for walkability; if a direction fails twice at the same coordinates, treat it as blocked, even if the preview marks it walkable. A ledge that blocks a direction counts as a hard block for return travel. Record blocked directions with their coordinates so they are not retried. Return the Pokemon Center route or the heal action taken.
