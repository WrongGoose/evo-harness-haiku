# Stop recall-driven loops; test with a step budget

Repeated pressing of A on the same ball or NPC produces the same description text and has not triggered a starter prompt. Do not spend long reasoning chains recalling the original game's script. After 2-3 identical interactions with no state change, change one variable (position, facing direction, or target) and log the result. Use B to close stray dialogue before moving. If coordinates disagree with the last movement result after a door transition, trust the state readout and re-check position before the next move.
