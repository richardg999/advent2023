f = open('advent3.in')
# g = open('advent3.out', 'w')
arr = []
for line in f.readlines():
    line = line.strip()
    arr.append(line)

N = len(arr)
M = len(arr[0])

# start and end are inclusive of word's col
def isSymbolAdj(row, start, end):
    for i in range(row-1, row+2):
        for j in range(start-1, end+2):
            if i < 0 or i >= N or j < 0 or j >= M:
                continue
            c = arr[i][j]
            if not c.isdigit() and c != '.':
                return True
    return False

gears = [[[1,0] for j in range(M)] for i in range(N)]

def addGear(num, row, start, end):
    for i in range(row-1, row+2):
        for j in range(start-1, end+2):
            if i < 0 or i >= N or j < 0 or j >= M:
                continue
            c = arr[i][j]
            if c == '*':
                gears[i][j][0] *= num
                gears[i][j][1] += 1
    return False

res = 0
for i in range(N):
    cur = ""
    for j in range(M):
        c: str = arr[i][j]
        if c.isdigit():
            cur += c
        elif len(cur) != 0:
            curNum = int(cur)
            end = j-1
            start = end-len(cur)+1
            # if isSymbolAdj(i, start, end):
            #     res += curNum
            #     print(curNum)
            #     g.write(cur)
            # else:
            #     g.write('X'*len(cur))
            addGear(curNum, i, start, end)
            cur = ""
        # if not c.isdigit():
        #     g.write(c)
    if len(cur) != 0:
        curNum = int(cur)
        end = M-1
        start = end-len(cur)+1
        # if isSymbolAdj(i, start, end):
        #     res += curNum
        #     print(curNum)
        addGear(curNum, i, start, end)
        cur = ""
    # g.write('\n')

for i in range(N):
    for j in range(M):
        gear = gears[i][j]
        if gear[1] == 2:
            res += gear[0]
            print(gear[0])
print(res)
