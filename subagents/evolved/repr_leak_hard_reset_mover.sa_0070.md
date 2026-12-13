# repr_leak_hard_reset_mover

Breaks any run of consecutive steps whose reasoning contains a raw Python object repr (e.g. 'ResponseAdapter object at 0x'). It issues one concrete press_buttons action per turn without trying to parse prior reasoning, and hands control back once the player's coordinates change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Repr-leaked tool_calls have produced no movement for 3+ turns at Route22 [33,15]. Hard reset to press_buttons. Move LEFT or toward the route target, verify position change, and only resume tool_calls after two confirmed effective inputs. Prioritize HP recovery because the lead Pokemon is at 3/24 HP.

## Returns when

Coordinates have changed by at least 2 tiles from the start position, OR 12 turns have elapsed.

## Instructions

Priority rule: if the last 3 or more consecutive turns show a repr-leak in reasoning AND the position is unchanged, hard-reset to press_buttons. Do not use tool_calls until at least 2 consecutive press_buttons calls have produced a position change or screen change. Choose directions that lead away from the current stuck cell, prefer the route direction, and avoid repeating a direction that produced no movement. Low-HP state (Charmander at 3/24 HP on Route22 in the most recent trace) should bias the choice toward heading to a Pokemon Center, not toward navigation sprints. Return once tool_calls has been re-verified to produce an effect.
