f = open('advent12.in')

dp = [[]]
# find ways to place nums[b:] in marks[a:]
def backtrack(marks, nums, a, b):
    if len(nums) == b:
        for i in range(a-1, len(marks)):
            if marks[i] == '#':
                return 0
        return 1
    if a >= len(marks):
        return 0
    if dp[a][b] != -1:
        return dp[a][b]
    num = nums[b]
    res = 0
    for pos in range(a, len(marks)-num + 1):
        allGood = True
        for i in range(a, pos):
            if marks[i] == '#':
                allGood = False
                break
        for i in range(num):
            if marks[pos+i] == '.':
                allGood = False
                break
        if b != len(nums)-1:
            if pos+num >= len(marks) or marks[pos+num] == '#':
                allGood = False
        if allGood:
            val = backtrack(marks, nums, pos+num+1, b+1)
            # if val > 0:
            #     print('Put word', b, ' at ', pos)
            res += val
    dp[a][b] = res
    return res

res = 0
for line in f.readlines():
    line = line.strip()
    marks, nums = line.split()
    nums = list(map(int, nums.split(',')))
    new_marks = marks
    new_nums = [] + nums
    for i in range(4):
        new_marks += '?' + marks
        new_nums += nums
    # print(new_marks, new_nums)
    dp = [[-1]*len(new_nums) for i in range(len(new_marks))]
    counts = backtrack(new_marks, new_nums, 0, 0)
    res += counts
    print(counts)
print(res)
