f = open('advent21.in')

dRow = [-1, 0, 1, 0] # N, E, S, W
dCol = [0, 1, 0, -1]

lines = []
for line in f.readlines():
    line = line.strip()
    lines.append(line)

N = len(lines)
M = len(lines[0])
print('N,M', N, M)
# graph = [['.']*M for i in range(N)]

# for i in range(N):
#     for j in range(M):
#         graph[i][j] = lines[i][j]
#         if graph[i][j] == 'S':
#             graph[i][j] = 'O'

def countFlood(startRow, startCol, length, isEven):
    graph = [['.']*M for i in range(N)]
    graph[startRow][startCol] = 'O'
    for iter in range(length):
        newGraph = [['.']*M for i in range(N)]
        for i in range(N):
            for j in range(M):
                if graph[i][j] == 'O':
                    newGraph[i][j] = 'O'
                    for k in range(4):
                        newI = i + dRow[k]
                        newJ = j + dCol[k]
                        if newI < 0 or newJ < 0 or newI >= N or newJ >= M:
                            continue
                        if lines[newI][newJ] == '#':
                            continue
                        newGraph[newI][newJ] = 'O'
        graph = newGraph
    res = 0
    isEven = not isEven # I screwed up, so I make this hack to flip the even and odd
    if isEven:
        needMod = 0
    else:
        needMod = 1
    for i in range(N):
        for j in range(M):
            if (i+j)%2 == needMod and graph[i][j] == 'O':
                res += 1
    # for line in graph:
    #     print(''.join(line))

    print(res)
    return res

# test1 = countFlood(65, 65, 64, True)

evens = countFlood(65, 0, 195, True)
odds = countFlood(65, 0, 195, False)
# assert(odds == countFlood(65, 0, 196, False))
# assert(evens == countFlood(65, 0, 196, True))

rightSide = countFlood(65, 0, 130, True)
topRightSmalls = countFlood(130, 0, 64, False)
topRightBigs = countFlood(130, 0, 195, True)

topSide = countFlood(130, 65, 130, True)
topLeftSmalls = countFlood(130, 130, 64, False)
topLeftBigs = countFlood(130, 130, 195, True)

leftSide = countFlood(65, 130, 130, True)
botLeftSmalls = countFlood(0, 130, 64, False)
botLeftBigs = countFlood(0, 130, 195, True)

botSide = countFlood(0, 65, 130, True)
botRightSmalls = countFlood(0, 0, 64, False)
botRightBigs = countFlood(0, 0, 195, True)


spine = 101150*odds + 101149*evens
corners = 101149*((202300-2)/2) * evens + 101149*(202300/2)*odds
print(spine, corners)
internals = 4*(spine+corners) + evens
print(internals)

externals = rightSide + topSide + leftSide + botSide + (202300-1)*(topRightBigs + topLeftBigs + botLeftBigs + botRightBigs) + 202300*(topRightSmalls + topLeftSmalls + botLeftSmalls + botRightSmalls)
print(externals)
print(internals + externals)