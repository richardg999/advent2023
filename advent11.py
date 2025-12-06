f = open('advent11.in')

graph = []
for line in f.readlines():
    line = line.strip()
    graph.append(line)

N = len(graph)
M = len(graph[0])

empty_rows = [False]*N
for i in range(N):
    isEmpty = True
    for j in range(M):
        if graph[i][j] == '#':
            isEmpty = False
            break
    empty_rows[i] = isEmpty

empty_cols = [False]*M
for j in range(M):
    isEmpty = True
    for i in range(N):
        if graph[i][j] == '#':
            isEmpty = False
            break
    empty_cols[j] = isEmpty

coords = []
addI = 0
addJ = 0
for i in range(N):
    addJ = 0
    if empty_rows[i]:
        addI += 1
        continue
    for j in range(M):
        if empty_cols[j]:
            addJ += 1
            continue
        if graph[i][j] == '#':
            coords.append((i+999999*addI, j+999999*addJ))

res = 0
K = len(coords)
for i in range(K):
    coord1 = coords[i]
    for j in range(i+1, K):
        coord2 = coords[j]
        pathLen = abs(coord1[0]-coord2[0]) + abs(coord1[1]-coord2[1])
        res += pathLen
        print(pathLen)
print(res)
