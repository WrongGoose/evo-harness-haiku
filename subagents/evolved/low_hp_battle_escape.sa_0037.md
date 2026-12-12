# low_hp_battle_escape

Decides between fleeing, healing, and fighting when the player's lead Pokemon HP is critically low in a wild battle.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

HP is critically low (below 25 percent). Stop route progress and head to the nearest Pokemon Center or heal before any further exploration.

## Returns when

Battle ended (won, fled, or whiteout) or the overworld is visible again.

## Instructions

Trigger when HP is below 25 percent of max, even outside battle. The current trajectory had HP 3/24 while the agent kept pathing east through Route 22 as if healthy. When this fires, pause route progress and prioritize heal routing: go to the nearest Pokemon Center via low_hp_pokecenter_router (sa_0040), or use a healing item if one is available. Do not continue exploration at low HP.
