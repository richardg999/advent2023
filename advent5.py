f = open('advent5.in')

def mapNext(mp, seed):
    for row in mp:
        dest = row[0]
        src = row[1]
        rng = row[2]
        if src <= seed < src+rng:
            return dest + seed-src
    return seed

def mapPrev(mp, seed):
    for row in mp:
        dest = row[0]
        src = row[1]
        rng = row[2]
        if dest <= seed < dest+rng:
            return src + seed-dest
    return seed


mps = []

_, seed_line = f.readline().strip().split(': ')
seeds = list(map(int, seed_line.split(' ')))

mp = []
idx = 2
lines = f.readlines()
while idx < len(lines):
    line = lines[idx]
    if line == '\n':
        idx += 2
        mps.append(mp)
        mp = []
        continue
    line = line.strip()
    mp.append(list(map(int, line.split(' '))))
    idx += 1
mps.append(mp)
print(mps)
# minLocation = 1000000000000
# for seed in seeds:
#     print('start seed', seed)
#     for mp in mps:
#         seed = mapNext(mp, seed)
#     print(seed)
#     minLocation = min(minLocation, seed)

kill = False
mps = list(reversed(mps))
for seed in range(100000000):
    # seed = 46
    initial = seed
    # print(initial, seed, mps)

    for mp in mps:
        seed = mapPrev(mp, seed)
        # print(seed)
    for i in range(len(seeds)//2):
        start = seeds[2*i]
        n = seeds[2*i+1]
        if start <= seed < start+n:
            print('found', initial)
            kill = True
            break
    if kill:
        break
    # break