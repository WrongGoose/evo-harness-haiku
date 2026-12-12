# Hard rule: 3 unparsed turns -> press_buttons immediately

If reasoning shows a raw object/adapter string or a truncated fragment for 3 turns in a row, the next action MUST be press_buttons with one direction. Do not call tool_calls again to re-think. At 50+ unparsed steps (steps 2951-3000 on Route22 at (3,10)/(3,11)) the loop never broke because no press was sent. Move first, then reassess from the new coordinates.
