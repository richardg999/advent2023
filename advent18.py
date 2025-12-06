from collections import defaultdict

from bisect import bisect_left

# bypass python stack recursion limit with bootstrap

from types import GeneratorType
def bootstrap(f, stack=[]):
    def wrappedfunc(*args, **kwargs):
        if stack:
            return f(*args, **kwargs)
        else:
            to = f(*args, **kwargs)
            while True:
                if type(to) is GeneratorType:
                    stack.append(to)
                    to = next(to)
                else:
                    stack.pop()
                    if not stack:
                        break
                    to = stack[-1].send(to)
            return to
    return wrappedfunc

f = open('advent18.in')

dRow = [-1, 0, 1, 0] # N, E, S, W
dCol = [0, 1, 0, -1]

dirMap = {
    'U': 0,
    'R': 1,
    'D': 2,
    'L': 3,
}

curX = 0
curY = 0

# graph = [['.']]
# graph = defaultdict(list)

minX = 0
minY = 0
maxX = 0
maxY = 0

xIndexes = []
yIndexes = []

lines = []



for line in f.readlines():
    line = line.strip()
    lines.append(line)
    dir, steps, color = line.split()
    color = color[2:-1]
    d = (int(color[-1]) + 3)%4
    steps = int(color[:-1], 16)


    # steps = int(steps)
    # d = dirMap[dir]
    curX += dRow[d]*steps
    curY += dCol[d]*steps
    xIndexes.append(curX)
    yIndexes.append(curY)
    xIndexes.append(curX+1)
    xIndexes.append(curX-1)
    yIndexes.append(curY+1)
    yIndexes.append(curY-1)
    # xIndexes.append(curX + dRow[d])
    # yIndexes.append(curY + dCol[d])
    # for step in range(int(steps)):
    #     curX += dRow[d]
    #     curY += dCol[d]
    #     minX = min(minX, curX)
    #     minY = min(minY, curY)
    #     maxX = max(maxX, curX)
    #     maxY = max(maxY, curY)

xIndexes = sorted(set(xIndexes))
yIndexes = sorted(set(yIndexes))
N = len(xIndexes)
M = len(yIndexes)

graph = [['.']*M for i in range(N)]

curX = 0
curY = 0
print(xIndexes)
print(yIndexes)
realX = bisect_left(xIndexes, curX)
realY = bisect_left(yIndexes, curY)
for line in lines:
    dir, steps, color = line.split()
    # d = dirMap[dir]
    # steps = int(steps)
    color = color[2:-1]
    d = (int(color[-1]) + 3)%4
    steps = int(color[:-1], 16)
    curX += dRow[d]*steps
    curY += dCol[d]*steps
    nextRealX = bisect_left(xIndexes, curX)
    nextRealY = bisect_left(yIndexes, curY)
    if dRow[d] != 0:
        assert(realY == nextRealY)
        for x in range(realX, nextRealX+dRow[d], dRow[d]):
            graph[x][realY] = '#'
    else:
        assert(realX == nextRealX)
        for y in range(realY, nextRealY+dCol[d], dCol[d]):
            graph[realX][y] = '#'
    realX = nextRealX
    realY = nextRealY

@bootstrap
def flood(i, j):
    if i < 0 or j < 0 or i >= N or j >= M:
        yield
    if graph[i][j] == '#':
        yield
    if graph[i][j] == '!':
        yield
    graph[i][j] = '!'
    for d in range(4):
        yield flood(i+dRow[d], j+dCol[d])
    yield


for i in range(N):
    for j in range(M):
        if i != 0 and j != 0 and i != N-1 and j != M-1:
            continue
        flood(i,j)

res = 0
for i in range(1, N):
    for j in range(1, M):
        if graph[i][j] != '!':# and graph[i-1][j] != '!' and graph[i-1][j-1] != '!' and graph[i][j-1] != '!':
            xGap = xIndexes[i] - xIndexes[i-1]
            yGap = yIndexes[j] - yIndexes[j-1]
            res += xGap*yGap
            # print(xGap*yGap)

total = 0
for i in range(1, N):
    for j in range(1, M):
        if graph[i][j] == '#' and (graph[i-1][j] == '!' or graph[i-1][j-1] == '!' or graph[i][j-1] == '!'):
            total += 1
print(total)

for line in graph:
    print(line)
print(res)

# answer is 50465


# for i, l in graph.items():
#     l.sort()

# res = 0
# graph = dict(graph)
# sortedKeys = sorted(graph.keys())
# for i in sortedKeys:
#     print(graph[i])
#     origRes = res
#     inside = False
#     res += 1
#     for j in range(1, len(graph[i])):
#         if graph[i][j][0]-1 == graph[i][j-1][0]:
#             res += 1
#             if (graph[i][j][1] == 0 or graph[i][j][1] == 2) and (graph[i][j-1][1] == 0 or graph[i][j-1][1] == 1):
#                 inside = not inside
#             else:
#                 continue
#         else:
#             # is separated out
#             inside = not inside
#             gap = graph[i][j][0] - graph[i][j-1][0] - 1
#             res += 1
#             if inside:
#                 res += gap

#     print(i, res-origRes)


# for i in range(len(graph)):
#     inside = False
#     for j in range(1, len(graph[i])):
#         if graph[i][j] == '.' and graph[i][j-1] == '#':
#             inside = True
#         elif graph[i][j] == '#' and graph[i][j-1] == '.':
#             inside = False
#         if inside and graph[i][j] == '.':
#             graph[i][j] = '!'

# for i in range(len(graph)):
#     for j in range(len(graph[i])):
#         if graph[i][j] != '.':
#             res += 1
