"""no_output_direct_press_fallback

no_output_direct_press_fallback did not break a ~50-step loop at Route22 (34,15)/(35,15). It presses without verifying position change, so it should be replaced by skill_0187-style verified stall breaking (see new no_output_stall_breaker_preferred_dir_verified).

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
