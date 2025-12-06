
f = open('advent9.in')

def extrapolate(nums):
    assert(len(nums) > 0)
    all_zeroes = True
    for num in nums:
        if num != 0:
            all_zeroes = False
            break
    if all_zeroes:
        return 0
    assert(len(nums) > 1)
    diffs = []
    prev = nums[0]
    for i in range(1, len(nums)):
        num = nums[i]
        diffs.append(num - prev)
        prev = num
    next_diff = extrapolate(diffs)
    return nums[-1] + next_diff

res = 0
for line in f.readlines():
    line = line.strip()
    nums = list(map(int, line.split()))
    nums = list(reversed(nums))
    next_num = extrapolate(nums)
    print(next_num)
    res += next_num
print(res)