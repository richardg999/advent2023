from collections import Counter

f = open('advent7.in')

card_to_new = {
    'T': 'A',
    'J': '0',
    'Q': 'C',
    'K': 'D',
    'A': 'E'
}

# 5A
# 4A1K
# 3A2K
# 3K2Q
# 3A1K1Q
# 2J231A
# 2T2917
# 2J1A1K1Q
# 1A1K1J1715

def convert_hand_to_key(hand):
    new_hand = list(map(lambda x: card_to_new[x] if x in card_to_new else x, hand))
    ctr_dict = Counter(new_hand)
    j_amt = ctr_dict['0']
    if '0' in ctr_dict:
        ctr_dict.pop('0')
    ctrs = list(ctr_dict.items())
    ctrs = map(lambda x: [x[1],x[0]], ctrs)
    ctrs = sorted(ctrs, reverse=True)
    if len(ctrs) == 0:
        ctrs = [[0, '0']]
    ctrs[0][0] += j_amt
    if ctrs[0][0] == 5:
        level = 6
    elif ctrs[0][0] == 4:
        level = 5
    elif ctrs[0][0] == 3 and ctrs[1][0] == 2:
        level = 4
    elif ctrs[0][0] == 3:
        level = 3
    elif ctrs[0][0] == 2 and ctrs[1][0] == 2:
        level = 2
    elif ctrs[0][0] == 2:
        level = 1
    else:
        level = 0
    return (level, new_hand)
    # return ctrs

hands = []
for line in f.readlines():
    line = line.strip()
    hand, bonus = line.split()
    key = convert_hand_to_key(hand)
    hands.append((key, int(bonus)))
hands.sort()
res = 0
# print(hands)
for i, (key, bonus) in enumerate(hands):
    if i > 0:
        assert(hands[i][0] != hands[i-1][0])
    print(key)
    res += (i+1)*bonus
    # print(res)
print(res)