# Route22 stall at [35,9], steps 351-400

Agent repeated tool calls at Route22 coords [35,9] for ~50 steps with no position change and unparseable reasoning. This is the same pattern as mem_0018 but a later occurrence. Recovery: if coords are unchanged for 5+ consecutive steps, stop repeating the same input. Try a different direction, check for a blocking NPC or menu, and re-read the screen before issuing more calls.
