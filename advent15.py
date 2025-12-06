from collections import defaultdict
f = open('advent15.in')

line = f.readline()
line = line.strip()
words = line.split(',')

def hash(s):
    h = 0
    for c in s:
        h += ord(c)
        h *= 17
        h %= 256
    return h

res = 0
mp = defaultdict(list)
for word in words:
    if word[-1] == '-':
        h = hash(word[:-1])
        print(word[:-1], hash(word[:-1]))
        idx = -1
        for i, tup in enumerate(mp[h]):
            if tup[0] == word[:-1]:
                idx = i
                break
        if idx != -1:
            mp[h].pop(idx)
    else:
        label, f = word.split('=')
        h = hash(label)
        f = int(f)
        idx = -1
        for i, tup in enumerate(mp[h]):
            if tup[0] == label:
                idx = i
                mp[h][i][1] = f
                break
        if idx == -1:
            mp[h].append([label, f])


print(dict(mp))
for k,v in mp.items():
    for i, tup in enumerate(v):
        f = tup[1]
        res += (k+1)*(i+1)*f
        print(res)

print(res)