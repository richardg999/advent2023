f = open('advent13.in')

graphs = []
curGraph = []
for line in f.readlines():
    if line == '\n':
        graphs.append(curGraph)
        curGraph = []
        continue
    curGraph.append(line.strip())
graphs.append(curGraph)

def findMirror(graph):
    # rows mirror
    N = len(graph)
    M = len(graph[0])
    for i in range(N-1): # boundary is between i,i+1
        numDiffs = 0
        for k in range(min(i+1, N-i-1)):
            row1 = graph[i-k]
            row2 = graph[i+1+k]
            for j in range(M):
                if row1[j] != row2[j]:
                    numDiffs += 1
            if numDiffs > 1:
                break
        if numDiffs == 1:
            return i
    return -1

def flip(graph):
    N = len(graph)
    M = len(graph[0])
    newGraph = [[] for i in range(M)]
    for i in range(M):
        for j in range(N):
            newGraph[i].append(graph[j][i])
    return newGraph

res = 0
for graph in graphs:
    mirror1 = findMirror(graph)
    if mirror1 != -1:
        res += 100*(mirror1+1)
    else:
        mirror2 = findMirror(flip(graph))
        assert(mirror2 != -1)
        res += mirror2+1
    print(res)

print(res)
