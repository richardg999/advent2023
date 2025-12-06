f = open('advent22.in')

rects = []

for line in f.readlines():
    line = line.strip()
    rect1, rect2 = line.split('~')
    x1,y1,z1 = map(int, rect1.split(','))
    x2,y2,z2 = map(int, rect2.split(','))
    rects.append((x1,y1,z1,x2,y2,z2))
    assert(z1 <= z2)

rects.sort(key=lambda rect: rect[2])

from collections import defaultdict
heights = defaultdict(lambda: defaultdict(int))
positions = defaultdict(lambda: defaultdict(lambda: defaultdict(int))) # 0 is empty, 1 is 0th index

newRects = []
for i, rect in enumerate(rects):
    print(rect)
    x1,y1,z1,x2,y2,z2 = rect
    if x1 != x2:
        assert(y1 == y2 and z1 == z2)
        maxHeight = 0
        assert(x1 < x2)
        for x in range(x1, x2+1):
            maxHeight = max(maxHeight, heights[x][y1])
        maxHeight += 1
        for x in range(x1, x2+1):
            heights[x][y1] = maxHeight
            positions[x][y1][maxHeight] = i+1
        newRects.append((x1,y1,maxHeight,x2,y2,maxHeight))
    elif y1 != y2:
        assert(z1 == z2)
        maxHeight = 0
        assert(y1 < y2)
        for y in range(y1, y2+1):
            maxHeight = max(maxHeight, heights[x1][y])
        maxHeight += 1
        for y in range(y1, y2+1):
            heights[x1][y] = maxHeight
            positions[x1][y][maxHeight] = i+1
        newRects.append((x1,y1,maxHeight,x2,y2,maxHeight))
    else:
        maxHeight = heights[x1][y1]
        origHeight = maxHeight
        maxHeight += z2-z1+1
        heights[x1][y1] = maxHeight
        for z in range(origHeight+1, maxHeight+1):
            positions[x1][y1][z] = i+1
        newRects.append((x1,y1,origHeight+1,x2,y2,maxHeight))

bricksToFall = defaultdict(list)
supportBricks = defaultdict(set)

for i, rect in enumerate(newRects):
    x1,y1,z1,x2,y2,z2 = rect
    rectsAbove = set()
    for x in range(x1, x2+1):
        for y in range(y1, y2+1):
            rectsAbove.add(positions[x][y][z2+1])
    if 0 in rectsAbove:
        rectsAbove.remove(0)
    isSafe = True
    for rectIdx in rectsAbove:
        x1,y1,z1,x2,y2,z2 = newRects[rectIdx-1]
        supports = set()
        for x in range(x1, x2+1):
            for y in range(y1, y2+1):
                supports.add(positions[x][y][z1-1])
        if 0 in supports:
            supports.remove(0)
        for support in supports:
            supportBricks[rectIdx-1].add(support-1)
        assert(len(supports) > 0)
        if len(supports) == 1:
            bricksToFall[i].append(rectIdx-1)
        else:
            print('rectIdx', rectIdx-1, 'is supported by', supports)
    # if isSafe:
    #     print('safe idx', i)
    #     res += 1
    # if bricksToFall != 0:
    #     print('brick ', i, ' will cause ', bricksToFall, ' bricks to fall')
    # res += bricksToFall

bricksToFall = dict(bricksToFall)

store = {}

# def dfs(brickIdx, toppledBricks):
#     if brickIdx in store:
#         return store[brickIdx]
#     ans = 1
#     if brickIdx not in bricksToFall:
#         ans = 1
#     else:
#         for brick in bricksToFall[brickIdx]:
#             ans += dfs(brick)
#     store[brickIdx] = ans
#     return ans

numBricks = len(newRects)
res = 0

supportBricks = dict(supportBricks)
print(supportBricks)

for brick in range(numBricks):
    toppledBricks = set()
    toppledBricks.add(brick)
    toppledLen = len(toppledBricks)
    while True:
        for brick2 in range(numBricks):
            if brick2 not in toppledBricks and brick2 in supportBricks and len(supportBricks[brick2].difference(toppledBricks)) == 0:
                toppledBricks.add(brick2)
        if len(toppledBricks) == toppledLen:
            break
        toppledLen = len(toppledBricks)
    print(toppledLen-1)
    res += toppledLen-1

print(res)