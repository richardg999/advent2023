f = open('advent17.in')

from heapq import heappop, heappush

dRow = [-1, 0, 1, 0] # N, E, S, W
dCol = [0, 1, 0, -1]
dSymbols = ['^', '>', 'v', '<']

graph = []
for line in f.readlines():
    line = line.strip()
    graph.append(line)

N = len(graph)
M = len(graph[0])

visited = [[[-1]*40 for j in range(M)] for i in range(N)]

h = []
heappush(h, (0, 0, 0, 1, 1))
heappush(h, (0, 0, 1, 0, 2))

debug = [[-1 for j in range(M)] for i in range(N)]

res = -1
while True:
    l,s,i,j,d = heappop(h)
    if i < 0 or j < 0 or i >= N or j >= M:
        continue
    if s > 9:
        continue
    if visited[i][j][d*10+s] != -1:
        continue
    visited[i][j][d*10+s] = d
    val = int(graph[i][j])
    if debug[i][j] == -1:
        debug[i][j] = (l+val, dSymbols[d])
    # debug[i][j].append(l+val)
    # print(i,j,d,l+val)
    if i == N-1 and j == M-1:
        if s < 3:
            continue
        res = l+val
        break
    if s < 3:
        heappush(h, (l+val, s+1, i+dRow[d], j+dCol[d], d))
        continue
    for dir in range(4):
        newS = 0
        if dir == d:
            newS = s+1
        if dir == (d+2)%4:
            continue
        heappush(h, (l+val, newS, i+dRow[dir], j+dCol[dir], dir))

# for line in debug:
#     print(line)
print(res)
