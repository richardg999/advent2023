f = open('advent4.in')

lines = []
res = 0
for line in f.readlines():
    line = line.strip()
    lines.append(line)

N = len(lines)
cards = [1]*N
for i, line in enumerate(lines):
    title, row = line.split(': ')
    nums = row.split(' ')
    winningNums = set()
    isWinningNum = True
    score = 0
    for num in nums:
        if num == '':
            continue
        if num == '|':
            isWinningNum = False
            continue
        if isWinningNum:
            winningNums.add(num)
        else:
            if num in winningNums:
                # print('n', num)
                score += 1
    for s in range(score):
        if i+s+1 < N:
            cards[i+s+1] += cards[i]
print(cards)
for card in cards:
    res += card
print(res)