"""Shortest bike route on the OSM road graph, preferring asphalt (car roads) over paved footways."""
import json, math, heapq, sys
d = json.load(open(sys.argv[1])); sc = json.load(open(sys.argv[2]))
LAT0, LON0 = sc['origin']; KX = 111320 * math.cos(math.radians(41.8902)); KY = 110574
CAR = {'primary', 'secondary', 'tertiary', 'unclassified', 'residential', 'living_street', 'service', 'primary_link', 'secondary_link', 'tertiary_link', 'trunk'}
SOFT = {'pedestrian': 2.5, 'cycleway': 1.5, 'footway': 3.5, 'path': 4}
pos, adj, asph, names, against = {}, {}, {}, {}, set()   # against: directed edges against a one-way street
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
        if t.get('oneway') == '-1': against.add((a, b))
        elif t.get('oneway') == 'yes' or t.get('junction') == 'roundabout': against.add((b, a))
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
def path(a, b, g):
    dist, prev, q = {a: 0}, {}, [(0, a)]
    while q:
        du, u = heapq.heappop(q)
        if u == b: break
        if du > dist[u]: continue
        for v, w in g[u]:
            if du + w < dist.get(v, 1e18): dist[v] = du + w; prev[v] = u; heapq.heappush(q, (du + w, v))
    out = [b]
    while out[-1] != a: out.append(prev[out[-1]])
    return out[::-1]
# Piazza Venezia -> Via del Teatro di Marcello -> Circo Massimo (Via dei Cerchi) -> Porta Capena -> Via di San Gregorio
# -> through the Arch of Constantine and close round the Colosseum (south, east, north) -> Via degli Annibaldi -> Via Cavour
# -> Piazza dei Cinquecento (Termini) -> Viale Luigi Einaudi -> Piazza della Repubblica -> Via Nazionale
# -> Largo Magnanapoli -> Via Quattro Novembre -> Piazza Venezia. No leg doubles back, so there are no U-turns
# the big loop: Piazza Venezia -> Castel Sant'Angelo -> St Peter's -> Tiber island -> Colosseum -> Trevi -> Piazza Venezia.
# Waypoints without a street snap to the nearest node of the car network (path cost prefers asphalt)
# The extra waypoints on footways keep the leg on the (partly pedestrian) Via della Conciliazione: with the map reaching further north
# the car streets through Prati would otherwise be cheaper
# start/finish at the west end of the Vittoriano's front. From Trevi the last leg runs along Via Nazionale, once round the
# fountain on Piazza della Repubblica (counterclockwise, as the traffic goes), out to La Sapienza and back (below), across
# Piazza dei Cinquecento in front of Termini, down Via Cavour and up Via dei Fori
# Imperiali onto the carriageway right in front of the monument (~40 m from it), then west to the start; the first leg
# turns north from there. (The front is a single carriageway reached only from Via dei Fori Imperiali, so coming from
# Piazza Venezia would turn back on itself.)
# Pantheon: from the north down Via della Maddalena and Via del Pantheon straight at the portico, across Piazza della
# Rotonda east of the fountain, then west in front of the portico to Salita de' Crescenzi. Trevi: from Via delle Muratte across
# Piazza di Trevi in front of the basin to Via del Lavatore (pedestrian streets, so these waypoints may snap to footways)
WP_A = [(-834, 575), (-1147, 1084, 'Via in Aquiro'), (-1310, 1150, 'Via della Maddalena', False), (-1293, 1050, 'Via del Pantheon', False), (-1284, 990, 'Piazza della Rotonda', False),
      (-1300, 973, 'Piazza della Rotonda', False), (-1345, 959, "Salita de' Crescenzi")]
# from Piazza di Trevi to the Spanish Steps: ~1 km (Via del Tritone, Via del Corso, Via dei Condotti, straight at the foot of the steps),
# on to Piazza del Popolo (Via del Babuino, once round the one-way ring, counterclockwise) and down Via di Ripetta to the Tiber
WP_STEPS = [(-908, 1269, 'Via del Tritone'), (-1022, 1274, 'Via del Corso'), (-1045, 1343, 'Via del Corso', False), (-1087, 1481, 'Via del Corso', False),
      (-1116, 1573, 'Via dei Condotti', False), (-1052, 1604, 'Via dei Condotti', False), (-920, 1670, 'Via dei Condotti', False), (-854, 1702, 'Via dei Condotti', False),
      (-924, 1789, 'Piazza di Spagna', False), (-930, 1796, 'Via del Babuino'), (-1132, 2026, 'Via del Babuino'), (-1274, 2188, 'Via del Babuino')]
# Piazza del Popolo: INSIDE the oval's wall, counterclockwise: in from Via del Babuino (south), along the south-east hemicycle past the
# fountain of Roma, across the open north side towards the gate, along the north-west hemicycle past Neptune and out to Via di Ripetta.
# The line is given in the piazza's frame as in roma3d.html (a towards the Pincio, b towards the gate; origin at the obelisk) and runs
# ~7 m inside the quarter of the oval wall taken from OSM
POP_O, POP_R = (-1329.9, 2252.9), math.atan2(0.312, 0.95)
WQ = [(75.1, 8.5), (74.4, 12.0), (73.4, 16.0), (71.7, 19.6), (69.8, 23.3), (67.7, 26.2), (64.5, 29.4), (60.3, 33.1), (57.3, 35.2), (55.6, 36.3), (52.0, 38.3), (48.5, 39.7), (43.9, 41.1), (39.6, 41.8)]
def popolo(a, b): return (POP_O[0] + a * math.cos(POP_R) - b * math.sin(POP_R), POP_O[1] + a * math.sin(POP_R) + b * math.cos(POP_R))
def inset(q, sa, sb): return (sa * q[0] * 0.91, sb * q[1] * 0.83)
_q = lambda sa, sb: [inset(q, sa, sb) for q in WQ]
# keep clear of the basins of Neptune and Roma in the middle of the hemicycles, which reach in to |a| = 67.2
def clear(p): a, b = p; return (math.copysign(min(abs(a), 63.5 + 0.045 * b * b), a), b) if abs(b) < 12 else p
POPOLO_LINE = [popolo(*clear(p)) for p in [(33, -79), (31, -62), (33, -46)] + _q(1, -1)[::-1] + [(68.5, -4), (68.5, 4)] + _q(1, 1)
               + [(24, 36), (0, 38), (-24, 36)] + _q(-1, 1)[::-1] + [(-68.5, 4), (-68.5, -4)] + _q(-1, -1) + [(-33, -46), (-33, -62)]]
WP_RIPETTA = [(-1338, 2171, 'Via di Ripetta'), (-1380, 1802, 'Via di Ripetta'), (-1410, 1561, 'Piazza del Porto di Ripetta')]
WP_B = [(-2120, 1340), (-2071, 1358, None, False), (-2103, 1350, None, False), (-2153, 1346.7, None, False), (-2234.6, 1337.7, None, False),
      (-2297.9, 1334.4, None, False), (-2383.4, 1345.5, None, False), (-2517.5, 1344.3, None, False), (-2600, 1342, 'Via della Conciliazione'), (-2877, 1332, None, False),
      (-2943, 1228, None, False), (-1100, 40), (-174, -211, 'Via di San Gregorio')]
WP_TREVI = [(-800, 1133, 'Via delle Muratte', False), (-770, 1153, 'Piazza di Trevi', False), (-760, 1158, 'Piazza di Trevi', False), (-748, 1162, 'Piazza di Trevi', False), (-737, 1165, 'Piazza di Trevi', False), (-735, 1167, 'Piazza di Trevi', False), (-705, 1170, 'Via del Lavatore', False)]
WP_NAZ = [(-150, 920, 'Via Nazionale'), (150, 1200, 'Via Nazionale'),
      (322, 1341, 'Piazza della Repubblica'), (347, 1369, 'Piazza della Repubblica'), (319, 1395, 'Piazza della Repubblica'), (293, 1371, 'Piazza della Repubblica'),
      (312, 1342, 'Piazza della Repubblica')]
# the detour to La Sapienza, between Piazza della Repubblica and Termini; up to Via Solferino it keeps to the one-way
# directions.
# Out: Viale Luigi Einaudi -> Via Marsala (north side of Termini) -> Viale Pretoriano -> Viale Piero Gobetti, straight at the
# university's entrance. Back: Viale Piero Gobetti's other carriageway -> Via dei Mille -> Piazza dell'Indipendenza ->
# Via Solferino -> Piazza dei Cinquecento
UNI_OUT = [(420, 1336, 'Viale Luigi Einaudi'), (997, 1190, 'Via Marsala'), (1599, 1292, 'Viale Piero Gobetti')]
UNI_BACK = [(1600, 1307, 'Viale Piero Gobetti'), (781, 1516, 'Via Solferino')]
# inside the campus: given as a line in the campus frame (as CAMPUS in roma3d.html: u along the axis from the Minerva
# statue to the Rettorato, v to its left), following the OSM lanes: in through the propylaea right of the axis (between the
# pillars at v = -4.5 and -13.5), counterclockwise round the basin in front of the Rettorato, out left of the axis
def campus(u, v, a=math.radians(20.7)): return (1843 + u * math.cos(a) - v * math.sin(a), 1391 + u * math.sin(a) + v * math.cos(a))
UNI_LINE = [campus(*p) for p in [
    (-240, -8.5), (-222, -8.8), (-196, -8.8), (-176, -10.3), (-161, -11.6), (-148, -12.8), (-141, -10.5), (-134, -5), (-127, -2.7),
    (-105, -2.5), (-85, -2.5), (-64, -2.6), (-44, -2.7), (-37.8, -4.8), (-32, -9), (-28.8, -13), (-28.1, -20), (-28.1, -26),
    (-25.8, -28.4), (-22.4, -29.8), (-19.6, -30.2), (-9, -30.2), (1.4, -30.1), (6.3, -28.9), (10.4, -25.8), (12.1, -23.8), (12, -12),
    (12, 0), (11.9, 12), (11.9, 22.8), (11.2, 27), (8.5, 29.4), (4, 30.1), (-10, 30.2), (-22, 30.3), (-26.5, 29), (-28.8, 25.5),
    (-29.2, 21), (-29.2, 17), (-30.5, 11.5), (-33.5, 8), (-37.3, 4), (-43.3, 2.2), (-63, 2), (-83, 1.9), (-105, 1.7), (-125.6, 1.5),
    (-133.8, 3.7), (-141, 7.5), (-148, 9.5), (-163, 9.8), (-178, 9.4), (-196, 8.8), (-222, 8.8), (-240, 8.3)]]
# from Via di San Gregorio through the central passage of the Arch of Constantine and close round the Colosseum: given as
# a line, because it crosses the pedestrian area. A curve leads up to the arch, straight through it along its axis (the
# same position and angle as the model in roma3d.html), a curve onto an oval 8 m outside the facade (semi-axes 94 x 78 m,
# turned by the colosseum angle), counterclockwise past the south, east and north side, and a curve out to the street
# that leads on north-west
ARCH, ARCH_N = (-142.9, -63.2), (0.2250, 0.9744)             # centre of the arch, direction of its passage (northwards)
def bezier(p0, d0, p1, d1, h0, h1, n):                       # from p0 heading d0 to p1 heading d1 (unit vectors, handle lengths)
    B = [p0, (p0[0] + d0[0] * h0, p0[1] + d0[1] * h0), (p1[0] - d1[0] * h1, p1[1] - d1[1] * h1), p1]
    return [tuple(sum(w * B[k][j] for k, w in enumerate(((1 - q) ** 3, 3 * q * (1 - q) ** 2, 3 * q * q * (1 - q), q ** 3))) for j in (0, 1))
            for q in (i / n for i in range(n + 1))]
def unit(x, y): return (x / math.hypot(x, y), y / math.hypot(x, y))
def col_line(start, heading, end, end_heading):
    c, s_ = math.cos(sc['colosseum']['angle']), math.sin(sc['colosseum']['angle'])
    def turned(u, v): return (u * c - v * s_, u * s_ + v * c)
    def oval(deg, a=94 + 8, b=78 + 8):
        t = math.radians(deg)
        return turned(a * math.cos(t), b * math.sin(t)), unit(*turned(-a * math.sin(t), b * math.cos(t)))
    def arch(d): return (ARCH[0] + ARCH_N[0] * d, ARCH[1] + ARCH_N[1] * d)
    return (bezier(start, heading, arch(-24), ARCH_N, 40, 30, 30) + [arch(d) for d in range(-21, 19, 3)]
            + bezier(arch(18), ARCH_N, *oval(-95), 48, 34, 36) + [oval(d)[0] for d in range(-92, 90, 3)]
            + bezier(*oval(90), end, end_heading, 36, 54, 30))
WP_END = [(567, 1201, 'Piazza dei Cinquecento'),
      (594, 1133, 'Via Cavour'), (480, 1040, 'Via Cavour'), (300, 790, 'Via Cavour'), (100, 560, 'Via Cavour'), (-313, 347, 'Via Cavour'),
      (-526, 392, 'Via dei Fori Imperiali'), (-755, 573, 'Piazza Venezia'), (-834, 575)]
oneway = {u: [(v, w) for v, w in e if (u, v) not in against] for u, e in adj.items()}
nodes, full = [], []
def road(wps, g):                   # append the shortest paths through the waypoints, starting from where the route is
    ns = [near(p) for p in wps]
    for n in ns:
        full.extend(path(full[-1], n, g)[1:] if full else [n])
        nodes.append(n)
def line(xy):                       # append a given polyline (on asphalt); its first and last point join the road legs
    for i, p in enumerate(xy):
        key = ('line', len(pos)); pos[key] = p
        if i: asph[(full[-1], key)] = True
        full.append(key)
road(WP_A, adj)
road(WP_TREVI, adj)
road(WP_STEPS, adj)
line(POPOLO_LINE)
first = near(WP_RIPETTA[0]); full.append(first); nodes.append(first)   # straight from the line onto the street
road(WP_RIPETTA[1:], adj)
road(WP_B, adj)
gate = near((-43, 175), car=False)                            # where the line round the Colosseum meets the street again
col = col_line(pos[full[-1]], unit(pos[full[-1]][0] - pos[full[-2]][0], pos[full[-1]][1] - pos[full[-2]][1]),
               pos[gate], unit(-11.7, 38.6))
line(col)
full.append(gate); nodes.append(gate)
road(WP_NAZ, adj)
road(UNI_OUT, oneway)
line(UNI_LINE)
first = near(UNI_BACK[0]); full.append(first); nodes.append(first)   # straight from the gate onto the street
road(UNI_BACK[1:], oneway)
road(WP_END, adj)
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
# Buildings the route runs through (the gate Porta Santo Spirito, a corner of the Quirinale drawn over the street): cut a corridor of
# 3.2 m either side of the route out of their footprint, so the rider passes a gap and not a wall. A footprint is clipped against
# the four half-planes of a rectangle round each route piece (Sutherland-Hodgman, piece by piece); the rest stays as new buildings.
CARVE = 3.2
def inside_poly(poly, x, y):
    ins = False
    for i in range(len(poly)):
        ax, ay = poly[i]; bx, by = poly[i - 1]
        if (ay > y) != (by > y) and x < (bx - ax) * (y - ay) / (by - ay) + ax: ins = not ins
    return ins
def clip_half(poly, nx, ny, c, keep):    # keep the part with keep * (n . p - c) >= 0
    out = []
    for i in range(len(poly)):
        p, q = poly[i - 1], poly[i]
        sp, sq = keep * (nx * p[0] + ny * p[1] - c), keep * (nx * q[0] + ny * q[1] - c)
        if (sp >= 0) != (sq >= 0): t = sp / (sp - sq); out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
        if sq >= 0: out.append(q)
    return out
def area(poly): return abs(sum(poly[i - 1][0] * poly[i][1] - poly[i][0] * poly[i - 1][1] for i in range(len(poly)))) / 2
def carve(poly, a, b):                   # poly minus the rectangle round the piece a -> b (half CARVE wide, CARVE beyond both ends)
    L = math.dist(a, b) or 1; ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    planes = [(ux, uy, ux * a[0] + uy * a[1] - CARVE), (-ux, -uy, -(ux * b[0] + uy * b[1]) - CARVE),
              (-uy, ux, -uy * a[0] + ux * a[1] - CARVE), (uy, -ux, uy * a[0] - ux * a[1] - CARVE)]   # inside = n . p - c >= 0
    out = []
    for i, (nx, ny, c) in enumerate(planes):
        piece = poly
        for (mx, my, d) in planes[:i]:
            piece = clip_half(piece, mx, my, d, 1) if piece else piece
        piece = clip_half(piece, nx, ny, c, -1) if piece else piece
        if len(piece) >= 3 and area(piece) > 1: out.append(piece)
    return out
segs = list(zip(clean, clean[1:]))
new_buildings, carved = [], 0
for b in sc['buildings']:
    if b.get('k') or b.get('m', 0) >= 3:
        new_buildings.append(b); continue
    o = b['o']; pieces = [[(o[i], o[i + 1]) for i in range(0, len(o), 2)]]
    holes = [[(h[i], h[i + 1]) for i in range(0, len(h), 2)] for h in b.get('h', [])]
    xs, ys = o[0::2], o[1::2]; box = (min(xs) - 1, min(ys) - 1, max(xs) + 1, max(ys) + 1)
    hit = False
    for a, c in segs:
        if max(a[0], c[0]) < box[0] or min(a[0], c[0]) > box[2] or max(a[1], c[1]) < box[1] or min(a[1], c[1]) > box[3]: continue
        n = max(1, int(math.dist(a, c)))
        if not any(inside_poly(pc, a[0] + (c[0] - a[0]) * k / n, a[1] + (c[1] - a[1]) * k / n) and not any(inside_poly(h, a[0] + (c[0] - a[0]) * k / n, a[1] + (c[1] - a[1]) * k / n) for h in holes)
                   for k in range(n + 1) for pc in pieces): continue
        pieces = [q for pc in pieces for q in carve(pc, a, c)]; hit = True
    if not hit: new_buildings.append(b); continue
    carved += 1
    for pc in pieces:
        nb = dict(b); nb['o'] = [round(v, 1) for p in pc for v in p]
        nb['h'] = [[round(v, 1) for p in h for v in p] for h in holes if inside_poly(pc, h[0][0], h[0][1])]
        new_buildings.append(nb)
sc['buildings'] = new_buildings
print(carved, 'buildings cut open along the route')
sc['route'] = [round(v, 1) for p in clean for v in p]
s = json.dumps(sc, separators=(',', ':'), ensure_ascii=False)
open(sys.argv[2], 'w').write(s); open(sys.argv[3], 'w').write('window.SCENE=' + s + ';')
