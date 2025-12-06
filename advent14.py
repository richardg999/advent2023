f = open('advent14.in')

graph = []
for line in f.readlines():
    line = line.strip()
    graph.append(line)

def init(graph):
    N = len(graph)
    M = len(graph[0])
    newGraph = [['']*M for i in range(N)]
    for i in range(N):
        for j in range(M):
            newGraph[i][j] = graph[i][j]
    return newGraph


def getLoad(graph):
    N = len(graph)
    M = len(graph[0])
    score = 0
    for i in range(N):
        for j in range(M):
            if graph[i][j] == 'O':
                score += N-i
    return score

def rollNorth(graph):
    N = len(graph)
    M = len(graph[0])
    for j in range(M):
        slot = 0
        for i in range(N):
            if graph[i][j] == '#':
                slot = i+1
            elif graph[i][j] == 'O':
                graph[i][j] = '.'
                graph[slot][j] = 'O'
                slot += 1

def rotateClockwise(graph):
    N = len(graph)
    M = len(graph[0])
    newGraph = [['']*N for i in range(M)]
    for j in range(M):
        for i in range(N-1, -1, -1):
            newGraph[j][N-i-1] = graph[i][j]
    return newGraph

def printGraph(graph):
    for line in graph:
        print(line)
    print()

def hash(graph):
    h = 0
    N = len(graph)
    M = len(graph[0])
    for i in range(N):
        for j in range(M):
            c = graph[i][j]
            if c == '#':
                h += 1
            elif c == 'O':
                h += 2
            h *= 3
    return h


graph = init(graph)
hashes = {}
# hashes[hash(graph)] = 0
loads = []
res = 0
for i in range(1000000000):
    rollNorth(graph)
    graph = rotateClockwise(graph)
    rollNorth(graph)
    graph = rotateClockwise(graph)
    rollNorth(graph)
    graph = rotateClockwise(graph)
    rollNorth(graph)
    graph = rotateClockwise(graph)
    h = hash(graph)
    if h in hashes:
        print('cycle', i - hashes[h])
        cycle = i-hashes[h]
        big = 1000000000
        # big = 10
        rem = (big-1 - hashes[h])%(cycle)
        res = loads[rem + hashes[h]]
        print(loads)
        print('res is located at', rem+hashes[h])
        print(hashes[h], i)
        print(cycle, rem)
        break
    hashes[h] = i
    loads.append(getLoad(graph))
print(res)
