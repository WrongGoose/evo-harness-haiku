# low_hp_item_heal_interrupt

Preempts navigation when the lead Pokemon is critically low on HP and heals with an item from the bag instead of walking or retrying blocked moves.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons, process_memory, run_skill, process_skill
- written by: evolved

## Directive

Lead Pokemon is critically low. Heal with an item or retreat to a Pokemon Center before any further exploration.

## Returns when

Lead HP is above 50%, or no healing route exists after two attempts and the retreat move has been started.

## Instructions

Trigger when the lead Pokemon's HP is at or below 25% of max, or below 6 HP absolute, and no battle is active. Step 1: read the bag and look for Potion, Super Potion, Hyper Potion, Max Potion, Full Restore, or Lemonade. If one is present, open the bag from the overworld and use it on the lead Pokemon. Step 2: if no healing item is available, stop attempting moves that have already failed at the same coordinate (for example, a ledge that has been bumped twice). Instead, pick the nearest known route back toward the last Pokemon Center and walk it. Never repeat a press sequence that left position unchanged for two consecutive attempts. Step 3: write a one-line note with HP and chosen action so the orchestrator can see the decision. If the agent's reasoning field is an unparsed object, still issue a concrete press_buttons action each turn rather than emitting a tool call with no effect.
