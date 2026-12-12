"""dialogue_loop_breaker

dialogue_loop_breaker. The successful break at step 138 was B followed by a single step DOWN away from the NPC. Prefer stepping away over repeated button presses; delegate to step_away_from_npc_loop.

effectiveness: medium
"""
max_steps = args.get('max_steps', 10)
closed = False
for i in range(max_steps):
    s = tools['get_game_state']()
    txt = str(s.get('state_text', ''))
    if 'Context: overworld' in txt:
        closed = True
        break
    tools['press_buttons'](buttons=['B'], reasoning='break dialogue loop')
result = {'closed': closed}
