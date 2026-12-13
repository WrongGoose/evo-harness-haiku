"""no_output_direct_press_fallback

Direct press is the working fallback, but it should be bounded by a max_tries and a position check, as in direct_press_until_position_changes_bounded.

effectiveness: medium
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
