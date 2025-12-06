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
idx = 0
steps = 0
cycle_start = False
prefix = -1
cycle = -1
sites = []
while True:
    side = 0 if steps_line[idx] == 'L' else 1
    for i in range(M):
        curs[i] = node_map[curs[i]][side]
    steps += 1
    idx += 1
    if idx == N:
        idx = 0
    print(steps, curs)
    if steps == 89644:
        break
    kill = True
    for cur in curs:
        if cur[-1] != 'Z':
            kill = False
    if kill:
        break
print(steps)

# checked until 5573311, nothing there