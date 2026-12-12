"""stuck_detector_check

Stuck detector failed to fire during a 30-step loop at the same position with repeated dialogue. Replaced with a version that compares position and dialogue text across calls and presses B on loop detection. Use dialogue_loop_breaker for dialogue loops.

effectiveness: low
"""
max_repeat = args.get('max_repeat', 4)
history = args.get('history', [])
st = tools['get_game_state']()
cur = {'pos': str(st.get('player_position')), 'text': str(st.get('state_text', ''))[:120]}
history.append(cur)
recent = history[-max_repeat:]
stuck = len(recent) == max_repeat and all(h == recent[0] for h in recent)
if stuck:
    tools['press_buttons'](buttons=['B'], reasoning='stuck_detector: repeated position and text, cancelling')
result = {'stuck': stuck, 'history': history[-20:], 'advice': 'Switch to a different target or route via bfs_walk_to_tile' if stuck else None}
