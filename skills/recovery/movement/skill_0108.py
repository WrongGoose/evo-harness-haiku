"""no_output_direct_press_fallback

no_output_direct_press_fallback: did not trigger during an 50-step unparsed-response stall in ViridianCity. Prefer skill_0258-style position-verified sweeps, or the new unparsed_stall_direct_press_position_verify skill, which requires no model reasoning.

effectiveness: low
"""
start = tools['get_game_state']()['player_position']
dirs = args.get('dirs', ['UP', 'DOWN', 'LEFT', 'RIGHT'])
max_tries = args.get('max_tries', 8)
moved = False
tried = []
for i in range(max_tries):
    d = dirs[i % len(dirs)]
    tools['press_buttons'](buttons=[d], reasoning='no-output unstick sweep ' + d)
    tried.append(d)
    s = tools['get_game_state']()
    if s['player_position'] != start:
        moved = True
        break
result = {'moved': moved, 'tried': tried, 'position': tools['get_game_state']()['player_position']}
