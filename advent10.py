f = open('advent10.in')

# 0 - N, 1 - E, 2 - S, 3 - W
pipe_dict = {
    '|': [0, -1, 2, -1],
    '-': [-1, 1, -1, 3],
    'L': [-1, -1, 1, 0],
    'J': [-1, 0, 3, -1],
    '7': [3, 2, -1, -1],
    'F': [1, -1, -1, 2],
}

# exit, enter
start_pipe_dict = [
    ['|', 'J', '.', 'L'],
    ['F', '-', 'L', '.'],
    ['.', '7', '|', 'F'],
    ['7', '.', 'J', '-'],
]

pipe_large_dict = {
    '|': [['.', 'P', '.'], ['.', 'P', '.'], ['.', 'P', '.']],
    '-': [['.', '.', '.'], ['P', 'P', 'P'], ['.', '.', '.']],
    'L': [['.', 'P', '.'], ['.', 'P', 'P'], ['.', '.', '.']],
    'J': [['.', 'P', '.'], ['P', 'P', '.'], ['.', '.', '.']],
    '7': [['.', '.', '.'], ['P', 'P', '.'], ['.', 'P', '.']],
    'F': [['.', '.', '.'], ['.', 'P', 'P'], ['.', 'P', '.']],
}

def drawSquare(row, col, pipe):
    schema = pipe_large_dict[pipe]
    for i in range(3):
        for j in range(3):
            graph2[row*3+i][col*3+j] = schema[i][j]

dRow = [-1, 0, 1, 0]
dCol = [0, 1, 0, -1]

graph = []
for line in f.readlines():
    line = line.strip()
    graph.append(line)

N = len(graph)
M = len(graph[0])
start = (-1, -1)
for i in range(N):
    for j in range(M):
        if graph[i][j] == 'S':
            start = (i,j)
            break

graph2 = [['.']*(3*M) for i in range(3*N)]
startExit = -1
startEnter = -1
res = 0
for i in range(4):
    curRow = start[0] + dRow[i]
    curCol = start[1] + dCol[i]
    cur = graph[curRow][curCol]
    prevDir = i
    loopLen = 0
    kill = False
    while cur != '.':
        loopLen += 1
        if cur == 'S':
            startExit = i
            startEnter = prevDir
            kill = True
            res = loopLen
            start_pipe = start_pipe_dict[startExit][startEnter]
            print(startExit, startEnter, start_pipe)
            assert(start_pipe != '.')
            drawSquare(curRow, curCol, start_pipe)
            break
        drawSquare(curRow, curCol, cur)
        nextDir = pipe_dict[cur][prevDir]
        if nextDir == -1:
            # hit pipe that's disconnected
            break
        assert(nextDir != -1)
        curRow += dRow[nextDir]
        curCol += dCol[nextDir]
        prevDir = nextDir
        cur = graph[curRow][curCol]
    if kill:
        break
    graph2 = [['.']*(3*M) for i in range(3*N)]

res //= 2
print(res)



def testSquare(row, col):
    for i in range(3):
        for j in range(3):
            c = graph2[row*3+i][col*3+j]
            if c != '.':
                return False
    return True

from collections import deque

q = deque()
q.append((0,0))
while len(q) != 0:
    i, j = q.popleft()
    if i < 0 or j < 0 or i >= 3*N or j >= 3*M:
        continue
    if graph2[i][j] != '.':
        continue
    graph2[i][j] = 'O'
    for k in range(4):
        q.append((i+ dRow[k], j + dCol[k]))


for line in graph2:
    print(line)

res = 0
for i in range(N):
    for j in range(M):
        if testSquare(i,j):
            res += 1
print(res)
