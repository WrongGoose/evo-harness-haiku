# Avoid long deliberation without moves

On Route 1 (steps 196-200) the agent spent several turns re-analyzing ledge rows without issuing movement. Commit to a short multi-step move (about 3-5 presses), then re-check the coordinates. Do not re-derive the whole map each turn.
