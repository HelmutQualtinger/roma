"""Shortest bike route on the OSM road graph, preferring asphalt (car roads) over paved footways."""
import json, math, heapq, sys
d = json.load(open(sys.argv[1])); sc = json.load(open(sys.argv[2]))
LAT0, LON0 = sc['origin']; KX = 111320 * math.cos(math.radians(41.8902)); KY = 110574
CAR = {'primary', 'secondary', 'tertiary', 'unclassified', 'residential', 'living_street', 'service', 'primary_link', 'secondary_link', 'tertiary_link', 'trunk'}
SOFT = {'pedestrian': 2.5, 'cycleway': 1.5, 'footway': 3.5, 'path': 4}
pos, adj, asph, names = {}, {}, {}, {}
for e in d['elements']:
    t = e.get('tags', {}); hw = t.get('highway')
    if e['type'] != 'way' or not hw or t.get('area') == 'yes' or t.get('tunnel') == 'yes' or t.get('layer', '0').startswith('-'): continue
    if hw in CAR: w = 1.0
    elif hw in SOFT: w = SOFT[hw]
    else: continue
    if t.get('access') in ('private', 'no') and hw == 'service': continue
    for n, g in zip(e['nodes'], e['geometry']):
        pos[n] = ((g['lon'] - LON0) * KX, (g['lat'] - LAT0) * KY)
        if t.get('name'): names.setdefault(n, set()).add(t['name'])
    for a, b in zip(e['nodes'], e['nodes'][1:]):
        L = math.dist(pos[a], pos[b]) * w
        adj.setdefault(a, []).append((b, L)); adj.setdefault(b, []).append((a, L))
        asph[(a, b)] = asph[(b, a)] = hw in CAR
# St Peter's Square is an OSM area without ways: link the end of the footway from Piazza Pio XII (in front of the obelisk)
# straight across the square to the footway at its south exit (Piazza del Sant'Uffizio), so the loop crosses the square
# and leaves it to the south instead of turning back on Via della Conciliazione
def _nearest(p): return min(adj, key=lambda n: math.dist(pos[n], p))
_a, _b = _nearest((-2877, 1332)), _nearest((-2943, 1228))
adj[_a].append((_b, math.dist(pos[_a], pos[_b]))); adj[_b].append((_a, math.dist(pos[_a], pos[_b])))
asph[(_a, _b)] = asph[(_b, _a)] = False
# Piazza di Trevi: the pedestrian nodes along the front of the basin are in OSM but not joined. Chain them east to west so the
# loop can run ~3 m in front of the basin (outside its keep-out) instead of 30 m away on the piazza's edge
_row = [_nearest(p) for p in [(-770, 1153), (-760, 1158), (-748, 1162), (-737, 1165), (-735, 1167), (-719, 1159)]]   # ends at the Via del Lavatore
for _a2, _b2 in zip(_row, _row[1:]):
    if not any(m == _b2 for m, _ in adj[_a2]):
        _d = math.dist(pos[_a2], pos[_b2]); adj[_a2].append((_b2, _d)); adj[_b2].append((_a2, _d)); asph[(_a2, _b2)] = asph[(_b2, _a2)] = False
def near(p, car=True):
    # a waypoint (x, y, 'Street') snaps only to nodes of that street, so the path cannot slip into a parallel alley
    # (x, y, None, False) may snap to a footway or pedestrian node (the pedestrian west side of the Colosseum)
    name = p[2] if len(p) > 2 else None
    car = car and (p[3] if len(p) > 3 else True)
    cands = [n for n in adj if (not car or any(asph[(n, m)] for m, _ in adj[n])) and (not name or name in names.get(n, ()))]
    return min(cands, key=lambda n: math.dist(pos[n], p[:2]))
def path(a, b):
    dist, prev, q = {a: 0}, {}, [(0, a)]
    while q:
        du, u = heapq.heappop(q)
        if u == b: break
        if du > dist[u]: continue
        for v, w in adj[u]:
            if du + w < dist.get(v, 1e18): dist[v] = du + w; prev[v] = u; heapq.heappush(q, (du + w, v))
    out = [b]
    while out[-1] != a: out.append(prev[out[-1]])
    return out[::-1]
# Piazza Venezia -> Via del Teatro di Marcello -> Circo Massimo (Via dei Cerchi) -> Porta Capena -> Via di San Gregorio
# -> around the Colosseum (south, east, north on Piazza del Colosseo) -> Via degli Annibaldi -> Via Cavour
# -> Piazza dei Cinquecento (Termini) -> Viale Luigi Einaudi -> Piazza della Repubblica -> Via Nazionale
# -> Largo Magnanapoli -> Via Quattro Novembre -> Piazza Venezia. No leg doubles back, so there are no U-turns
COL = 'Piazza del Colosseo'
# the big loop: Piazza Venezia -> Castel Sant'Angelo -> St Peter's -> Tiber island -> Colosseum -> Trevi -> Piazza Venezia.
# Waypoints without a street snap to the nearest node of the car network (path cost prefers asphalt)
# The extra waypoints on footways keep the leg on the (partly pedestrian) Via della Conciliazione: with the map reaching further north
# the car streets through Prati would otherwise be cheaper
# start/finish at the west end of the Vittoriano's front. From Trevi the last leg runs along Via Nazionale, once round the
# fountain on Piazza della Repubblica (counterclockwise, as the traffic goes), along Viale Luigi Einaudi and across Piazza dei
# Cinquecento in front of Termini, down Via Cavour and up Via dei Fori
# Imperiali onto the carriageway right in front of the monument (~40 m from it), then west to the start; the first leg
# turns north from there. (The front is a single carriageway reached only from Via dei Fori Imperiali, so coming from
# Piazza Venezia would turn back on itself.)
# Pantheon: from the north down Via della Maddalena and Via del Pantheon straight at the portico, across Piazza della
# Rotonda east of the fountain, then west in front of the portico to Salita de' Crescenzi. Trevi: from Via delle Muratte across
# Piazza di Trevi in front of the basin to Via del Lavatore (pedestrian streets, so these waypoints may snap to footways)
WP = [(-834, 575), (-1147, 1084, 'Via in Aquiro'), (-1310, 1150, 'Via della Maddalena', False), (-1293, 1050, 'Via del Pantheon', False), (-1284, 990, 'Piazza della Rotonda', False),
      (-1300, 973, 'Piazza della Rotonda', False), (-1345, 959, "Salita de' Crescenzi"),
      (-2120, 1340), (-2071, 1358, None, False), (-2103, 1350, None, False), (-2153, 1346.7, None, False), (-2234.6, 1337.7, None, False),
      (-2297.9, 1334.4, None, False), (-2383.4, 1345.5, None, False), (-2517.5, 1344.3, None, False), (-2600, 1342, 'Via della Conciliazione'), (-2877, 1332, None, False),
      (-2943, 1228, None, False), (-1100, 40), (86, -123, COL), (155, 0, COL), (141, 51, COL),
      (-800, 1133, 'Via delle Muratte', False), (-770, 1153, 'Piazza di Trevi', False), (-760, 1158, 'Piazza di Trevi', False), (-748, 1162, 'Piazza di Trevi', False), (-737, 1165, 'Piazza di Trevi', False), (-735, 1167, 'Piazza di Trevi', False), (-705, 1170, 'Via del Lavatore', False),
      (-150, 920, 'Via Nazionale'), (150, 1200, 'Via Nazionale'),
      (322, 1341, 'Piazza della Repubblica'), (347, 1369, 'Piazza della Repubblica'), (319, 1395, 'Piazza della Repubblica'), (293, 1371, 'Piazza della Repubblica'),
      (312, 1342, 'Piazza della Repubblica'), (420, 1336, 'Viale Luigi Einaudi'), (529, 1288, 'Piazza dei Cinquecento'), (567, 1201, 'Piazza dei Cinquecento'),
      (594, 1133, 'Via Cavour'), (480, 1040, 'Via Cavour'), (300, 790, 'Via Cavour'), (100, 560, 'Via Cavour'), (-313, 347, 'Via Cavour'),
      (-526, 392, 'Via dei Fori Imperiali'), (-755, 573, 'Piazza Venezia'), (-834, 575)]
nodes = [near(p) for p in WP]
full = [nodes[0]]
for a, b in zip(nodes, nodes[1:]): full += path(a, b)[1:]
pts = [pos[n] for n in full]
clean = [pts[0]]
for p in pts[1:]:
    if math.dist(p, clean[-1]) > 2.5: clean.append(p)
def turn(a, b, c):
    h1 = math.atan2(b[1] - a[1], b[0] - a[0]); h2 = math.atan2(c[1] - b[1], c[0] - b[0])
    return abs(math.atan2(math.sin(h2 - h1), math.cos(h2 - h1)))
# closed loop: the start/finish must not sit on a dead-end stub, or every new lap would begin with a U-turn.
# Move the seam forward until arrival and departure continue in roughly the same direction
while math.dist(clean[0], clean[-1]) < 3 and len(clean) > 4 and turn(clean[-2], clean[0], clean[1]) > math.radians(100):
    clean = clean[1:-1] + [clean[1]]
    if math.dist(clean[-1], clean[-2]) < 2.5: del clean[-2]
changed = True
while changed:                      # drop dead-end spikes (waypoint stubs, one-way carriageway switches)
    changed = False
    for i in range(1, len(clean) - 1):
        if turn(clean[i - 1], clean[i], clean[i + 1]) > math.radians(100):
            del clean[i]; changed = True; break
L = sum(math.dist(a, b) for a, b in zip(clean, clean[1:]))
on = sum(math.dist(pos[a], pos[b]) for a, b in zip(full, full[1:]) if asph.get((a, b)))
print(f'{len(clean)} pts, {L:.0f} m, asphalt {on / L * 100:.0f}%', [tuple(round(c) for c in pos[n]) for n in nodes])
sc['route'] = [round(v, 1) for p in clean for v in p]
s = json.dumps(sc, separators=(',', ':'), ensure_ascii=False)
open(sys.argv[2], 'w').write(s); open(sys.argv[3], 'w').write('window.SCENE=' + s + ';')
