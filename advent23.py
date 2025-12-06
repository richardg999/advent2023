f = open('advent23.in')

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

dRow = [-1, 0, 1, 0] # N, E, S, W
dCol = [0, 1, 0, -1]

# dRow = [0, 1, 0, -1]
# dCol = [-1, 0, 1, 0]

symbols = ['v', '<', '^', '>']

graph = []
for line in f.readlines():
    line = line.strip()
    graph.append(line)

from collections import deque
q = deque()

N = len(graph)
M = len(graph[0])
startCol = -1
endCol = -1
for j in range(M):
    if graph[0][j] == '.':
        startCol = j
    if graph[-1][j] == '.':
        endCol = j
realStartCol = startCol
realEndCol = endCol

nodes = set()
nodes.add((0, startCol))
nodes.add((M-1, endCol))
for row in range(N):
    for col in range(M):
        if graph[row][col] == '#':
            continue
        options = []
        for k in range(4):
            newRow = row + dRow[k]
            newCol = col + dCol[k]
            if newRow < 0 or newCol < 0 or newRow >= N or newCol >= M:
                continue
            if graph[newRow][newCol] == '#':
                continue
            options.append((newRow, newCol))
        if len(options) > 2:
            nodes.add((row, col))
nodeSet = nodes
nodes = sorted(nodes)
print(nodes)
print(len(nodes))
K = len(nodes)
edges = [[-1]*K for k in range(K)]



def findLongestPath(startRow, startCol, endRow, endCol):
    scores = []
    maxScore = 0
    q.append((startRow, startCol, -1, -1, set(), 0))
    while len(q) != 0:
        row, col, prevRow, prevCol, seen, score = q.pop()
        # print(row, col)
        # if (row, col) in seen:
        #     continue
        if row == endRow and col == endCol:
            scores.append(score)
            maxScore = max(maxScore, score)
            # print(score, maxScore)
            continue
        if ( row != startRow or col != startCol) and (row, col) in nodeSet:
            continue
        options = []
        for k in range(4):
            newRow = row + dRow[k]
            newCol = col + dCol[k]
            if newRow == prevRow and newCol == prevCol:
                continue
            if newRow < 0 or newCol < 0 or newRow >= N or newCol >= M:
                continue
            if graph[newRow][newCol] == '#':
                continue
            # if graph[newRow][newCol] != '.' and graph[newRow][newCol] != symbols[k]:
            #     continue
            options.append((newRow, newCol))
        if len(options) > 1:
            seen = seen.copy()
            seen.add((row, col))
        for newRow, newCol in options:
            q.append((newRow, newCol, row, col, seen, score+1))
    scores.sort()
    if len(scores) == 0:
        return -1
    print(scores[-1])
    return scores[-1]

# 6310

for i in range(K):
    for j in range(i+1, K):
        edge = findLongestPath(nodes[i][0], nodes[i][1], nodes[j][0], nodes[j][1])
        edges[i][j] = edge
        edges[j][i] = edge

print(edges)
for i, edgeRow in enumerate(edges):
    line = ''
    for num in edgeRow:
        line += ' ' + str(num)
    print(i, ':', line)

dp = [{} for k in range(K)]

@bootstrap
def recurse(node, seen):
    if seen in dp[node]:
        yield dp[node][seen]
    if (1 << node) & seen == 0:
        yield -1
    if node == 0 and seen == 1:
        dp[node][seen] = 0
        yield 0
    newSeen = seen & (~(1 << node))
    if newSeen < 0:
        assert(False)

    maxPath = -1
    for k in range(K):
        if edges[node][k] != -1:
            path = yield recurse(k, newSeen)
            if path != -1:
                maxPath = max(maxPath, path+edges[node][k])
    dp[node][seen] = maxPath
    # print('good', node, seen, maxPath)
    yield maxPath

# firstSeen = 0
# for k in range(K):
#     firstSeen += 1 << k

# res = recurse(K-1, firstSeen)
# print(res)


ress = []
q = deque()
q.append((0, 0, 0))
maxRes = 0
while len(q) != 0:
    node, seen, score = q.pop()
    if (1 << node) & seen > 0:
        continue
    seen += 1 << node
    # if not seen in dp[node]:
    #     ans = recurse(node, seen)
    # if score < dp[node][seen]:
    #     # print('cur score too low')
    #     continue
    # print(node, seen, score)
    if node == K-1:
        ress.append(score)
        # print(score)
        maxRes = max(maxRes, score)
        print('scores:', score, maxRes)
        continue
    options = []
    for k in range(K):
        if edges[node][k] != -1:
            cost = edges[node][k]
            options.append((score+cost, k, seen))
    # options.sort(reverse=True)
    for cost, k, seen in options:
        q.append((k, seen, cost))

ress.sort()
res = ress[-1]
print(res)
# 6526