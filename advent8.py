# from collections import defaultdict
from chrem import chrem_multiple

f = open('advent8.in')


steps_line = f.readline().strip()
f.readline()

node_map = {}
for line in f.readlines():
    line = line.strip()
    node, dests = line.split(' = ')
    l, r = dests[1:-1].split(', ')
    node_map[node] = (l, r)

N = len(steps_line)

curs = []
for node in node_map.keys():
    if node[-1] == 'A':
        curs.append(node)

M = len(curs)
# prefixes = [0]*M
# cycles = [0]*M
# sites = [[] for i in range(M)]

def get_cycle(cur):
    seen = set()
    idx = 0
    steps = 0
    cycle_start = False
    prefix = -1
    cycle = -1
    sites = []
    while True:
        side = 0 if steps_line[idx] == 'L' else 1
        cur = node_map[cur][side]
        steps += 1
        idx += 1
        if idx == N:
            idx = 0
        if not cycle_start and cur[-1] == 'Z':
            if (idx, cur) in seen:
                cycle_start = True
                prefix = steps
                sites.append((0, idx, cur))
            seen.add((idx, cur))
        if cycle_start and cur[-1] == 'Z':

            if idx == sites[0][1] and cur == sites[0][2] and steps != prefix:
                cycle = steps-prefix
                print(prefix, cycle, sites)
                return prefix, cycle, sites
            if steps != prefix:
                sites.append((steps - prefix, idx, cur))

prefixes = []
cycles = []
sitess = []
max_prefix = 0
for cur in curs:
    prefix, cycle, sites = get_cycle(cur)
    prefixes.append(prefix)
    cycles.append(cycle)
    max_prefix = max(max_prefix, prefix)
    sitess.append(sites)

rems = []
congruences = []
for i in range(M):
    prefix = prefixes[i]
    cycle = cycles[i]
    sites = sitess[i]
    rem = max_prefix - prefix
    rem %= cycle
    rem = cycle - rem
    rems.append(rem)
    congruences.append((rem, cycle))

print(congruences)
a, n = chrem_multiple(congruences)
print(a, n)
res = a+ max_prefix
print(res)
