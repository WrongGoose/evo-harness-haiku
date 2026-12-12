# Route22 (3-4,10) unparsed loop, steps 3051-3100

Steps 3051-3100: most turns returned unparsed tool_calls with no movement while at (3,10). UP from (3,10) is blocked (ledge at (3,9), see mem_0047; UP failed twice at step 3071/3083). RIGHT from (3,10) moved the agent to (4,10) at step 3094. After 2-3 unparsed turns, send press_buttons immediately with a direction that has already moved (RIGHT from (3,10)) rather than re-deliberating. Charmander is at 3/24 HP, so prioritize reaching Viridian Pokemon Center over exploring.
