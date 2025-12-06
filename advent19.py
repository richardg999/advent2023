f = open('advent19.in')

from types import GeneratorType
def bootstrap(f, stack=[]):
    def wrappedfunc(*args, **kwargs):
        if stack:
            return f(*args, **kwargs)
        else:
            to = f(*args, **kwargs)
            while True:
                if type(to) is GeneratorType:
                    stack.append(to)
                    to = next(to)
                else:
                    stack.pop()
                    if not stack:
                        break
                    to = stack[-1].send(to)
            return to
    return wrappedfunc

ruleDict = {}
parts = []

rulePhase = True
for line in f.readlines():
    line = line.strip()
    if line == "":
        rulePhase = False
        continue
    if rulePhase:
        name, rule_strings = line[:-1].split('{')
        rule_strings = rule_strings.split(',')
        rules = []
        for rule_string in rule_strings:
            if ':' in rule_string:
                expr, res = rule_string.split(':')
                if '<' in expr:
                    symbol = '<'
                else:
                    assert('>' in expr)
                    symbol = '>'
                var, num = expr.split(symbol)
                num = int(num)
                rules.append([var, symbol, num, res])
            else:
                rules.append([rule_string])
        ruleDict[name] = rules
    else:
        pairs = line[1:-1].split(',')
        part = {}
        for pair in pairs:
            var, num = pair.split('=')
            num = int(num)
            part[var] = num
        parts.append(part)

def flipRule(rule):
    var, op, num = rule
    if op == '>':
        return (var, '<', num+1)
    else:
        return (var, '>', num-1)

res = 0

# @bootstrap
def dfs(curRule, seenRules):
    if curRule == 'R':
        return
    if curRule == 'A':
        # inclusive limits
        base = {'x': [1,4000], 'm': [1,4000], 'a': [1,4000], 's': [1,4000]}
        for var, op, num in seenRules:
            if op == '>':
                base[var][0] = max(num+1, base[var][0])
            else: # <
                base[var][1] = min(num-1, base[var][1])
        curRes = 1
        for var, limits in base.items():
            if limits[0] > limits[1]:
                curRes = 0
                break
            curRes *= limits[1]-limits[0]+1
        global res
        res += curRes
        if curRes != 0:
            print(seenRules)
            print(base)
        print(curRes)
        # the design of the problem prevents two bases from ever conflicting (due to the flip rule)
        return
    rules = ruleDict[curRule]
    for rule in rules:
        if len(rule) == 1:
            dfs(rule[0], seenRules)
            for k in range(len(rules)-1):
                seenRules.pop()
            break
        else:
            var, op, num, dest = rule
            seenRules.append((var, op, num))
            dfs(dest, seenRules)
            seenRules.pop()
            seenRules.append(flipRule((var, op, num)))
    return

dfs('in', [])
print(res)
# res = 0
# for part in parts:
#     curRule = 'in'
#     while curRule != 'R' and curRule != 'A':
#         rules = ruleDict[curRule]
#         for rule in rules:
#             if len(rule) == 1:
#                 curRule = rule[0]
#                 break
#             var, op, num, dest = rule
#             test = False
#             if op == '>':
#                 if part[var] > num:
#                     curRule = dest
#                     break
#             else:
#                 if part[var] < num:
#                     curRule = dest
#                     break
#     print(curRule)
#     if curRule == 'A':
#         partValue = part['x'] + part['m'] + part['a'] + part['s']
#         print(partValue)
#         res += partValue

# print(res)