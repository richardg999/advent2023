f = open('advent16.in')

graph = []
for line in f.readlines():
    line = line.strip()
    graph.append(line)

N = len(graph)
M = len(graph[0])

dRow = [-1, 0, 1, 0] # N, E, S, W
dCol = [0, 1, 0, -1]
mapping1 = [3, 2, 1, 0] # \
mapping2 = [1, 0, 3, 2] # /

from collections import deque

starts = []
for i in range(N):
    starts.append((i, 0, 1))
    starts.append((i, M-1, 3))
for j in range(M):
    starts.append((0, j, 2))
    starts.append((N-1, j, 0))

maxRes = 0
for start in starts:
    track = [[[False]*4 for j in range(M)] for i in range(N)]
    q = deque()
    q.append(start)
    while len(q) != 0:
        i, j, d = q.popleft()
        if i < 0 or i >= N or j < 0 or j >= M:
            continue
        if track[i][j][d]:
            continue
        c = graph[i][j]
        track[i][j][d] = True
        if c == '.':
            q.append((i+dRow[d], j+dCol[d], d))
        elif c == '|':
            if d == 1 or d == 3:
                q.append((i+dRow[0], j+dCol[0], 0))
                q.append((i+dRow[2], j+dCol[2], 2))
            else:
                q.append((i+dRow[d], j+dCol[d], d))
        elif c == '-':
            if d == 0 or d == 2:
                q.append((i+dRow[1], j+dCol[1], 1))
                q.append((i+dRow[3], j+dCol[3], 3))
            else:
                q.append((i+dRow[d], j+dCol[d], d))
        elif c == '\\':
            newD = mapping1[d]
            q.append((i+dRow[newD], j+dCol[newD], newD))
        elif c == '/':
            newD = mapping2[d]
            q.append((i+dRow[newD], j+dCol[newD], newD))

    res = 0
    for i in range(N):
        for j in range(M):
            c = any(track[i][j])
            if c:
                res += 1
    print(res)
    maxRes = max(maxRes, res)
print(maxRes)