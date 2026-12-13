# low_hp_stall_heal_override

Overrides route-following when the party lead is critically low and the orchestrator is stalled. It forces a heal route or a safe retreat before any further exploration.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, process_skill
- written by: evolved

## Directive

Restore party HP by routing to the nearest known Pokemon Center or retreat to safe ground, then hand control back.

## Returns when

Party lead HP above 50%, or a Pokemon Center has been entered, or 20 turns have elapsed.

## Instructions

Trigger when the lead Pokemon has HP at or below 20% and the main route has been stalled for 5+ steps. Priorities: (1) Read HP and location. (2) If a Pokemon Center is known from memory, navigate toward it using short direction sequences. (3) If no center is known, retreat away from the stall point to a previously visited tile, avoiding wild encounters where possible. (4) If in battle, use the run option or switch out rather than attacking. (5) Once healed, or if HP is restored above 50%, return control. Keep reasoning to one sentence per step and always produce a real action.
