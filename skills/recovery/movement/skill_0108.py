"""no_output_direct_press_fallback

no_output_direct_press_fallback: during the Route22 loop (steps ~10452-10496) this did not break the stall. Prefer bounded_dir_press_until_moved_or_exit, which returns a moved flag and stops on success.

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
