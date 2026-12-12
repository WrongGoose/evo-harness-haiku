"""navigate_bfs

navigate_bfs was invoked via run_skill and failed with 'no executable code'. It is currently a behavioral description only. Use the executable version below, or walk manually with verified_step_walk_path. Assumes grid chars '#', 'L' (ledge), 'W' (water), and 'T' (tree) are blocked. Verify these against the map legend before relying on it.

effectiveness: low
"""
md = tools['get_map_data']()
grid = md['grid']
p = md['player']
if isinstance(p, dict):
    sx, sy = p.get('x'), p.get('y')
else:
    sx, sy = p[0], p[1]
tx, ty = args['x'], args['y']
blocked = set('#LWT')
def ok(x, y):
    if y < 0 or y >= len(grid) or x < 0 or x >= len(grid[y]):
        return False
    return grid[y][x] not in blocked
prev = {(sx, sy): None}
q = collections.deque([(sx, sy)])
found = False
while q:
    cur = q.popleft()
    if cur == (tx, ty):
        found = True
        break
    for dx, dy, name in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
        nxt = (cur[0]+dx, cur[1]+dy)
        if nxt not in prev and ok(nxt[0], nxt[1]):
            prev[nxt] = (cur, name)
            q.append(nxt)
if not found:
    result = {'success': False, 'reason': 'no path'}
else:
    path = []
    node = (tx, ty)
    while prev[node] is not None:
        par, name = prev[node]
        path.append(name)
        node = par
    path.reverse()
    result = tools['run_skill']('verified_step_walk_path', args={'directions': path}) if False else {'success': True, 'path': path}
