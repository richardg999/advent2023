f = open('advent20.in')

moduleDests = {} # input -> outputs
conjInputs = {} # conj -> input -> pulse (T/F)
flipFlopState = {} # flipflop -> pulse

lines = []
for line in f.readlines():
    line = line.strip()
    lines.append(line)
    input, outputs = line.split(' -> ')
    if input[0] == '&':
        input = input[1:]
        conjInputs[input] = {}
    elif input[0] == '%':
        input = input[1:]
        flipFlopState[input] = False
    else:
        assert(input == 'broadcaster')
    outputs = outputs.split(', ')
    moduleDests[input] = outputs

for input, outputs in moduleDests.items():
    for output in outputs:
        if output in conjInputs:
            conjInputs[output][input] = False

from collections import deque
q = deque()

lows = 0
highs = 0

for iter in range(10000):
    print('iter', iter)
    lows += 1
    for dest in moduleDests['broadcaster']:
        q.append((dest, False, 'broadcaster'))

    while len(q) != 0:
        dest, pulse, src = q.popleft()
        if pulse:
            highs += 1
        else:
            lows += 1
        # print(dest, pulse)
        if dest == 'th':
            print(dest, pulse, src)
        if dest == 'rx' and pulse == False:
            print(pulse, iter)
        assert(dest != 'broadcaster')
        if dest in conjInputs:
            # conjunction
            conjInputs[dest][src] = pulse
            allHigh = True
            for k,v in conjInputs[dest].items():
                if v == False:
                    allHigh = False
            for output in moduleDests[dest]:
                q.append((output, not allHigh, dest))
        elif dest in flipFlopState:
            # flip-flop
            state = flipFlopState[dest]
            if pulse == False:
                for output in moduleDests[dest]:
                    q.append((output, not state, dest))
                flipFlopState[dest] = not state

print(lows * highs)
print(3739*3793*3923*4027)