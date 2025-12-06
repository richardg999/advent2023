f = open('advent24.in')

# def getIntersection(path1, path2):
#     px1,py1,pz1,vx1,vy1,vz1 = path1
#     px2,py2,pz2,vx2,vy2,vz2 = path2
#     a1 = vy1
#     b1 = -vx1
#     c1 = a1*px1 + b1*py1
#     a2 = vy2
#     b2 = -vx2
#     c2 = a2*px2 + b2*py2
#     det = a1*b2 - a2*b1
#     if det == 0:
#         return None
#     x = (b2*c1 - b1*c2)/det
#     y = (a1*c2-a2*c1)/det
#     return (x,y)

# def isFuture(path, x,y):
#     px,py,pz,vx,vy,vz = path
#     if (x-px)/vx > 0 and (y-py)/vy > 0:
#         return True
#     else:
#         return False

paths = []

for line in f.readlines():
    line = line.strip()
    pos, velocity = line.split(' @ ')
    px,py,pz = map(int, pos.split(', '))
    vx,vy,vz = map(int, velocity.split(', '))
    assert(vx !=0 and vy != 0)

    paths.append((px,py,pz,vx,vy,vz))

# N = len(paths)
print(paths)

# # lowBound = 7
# # highBound = 27
# lowBound = 200000000000000
# highBound = 400000000000000

# res = 0
# for i in range(N):
#     for j in range(i+1, N):
#         intersection = getIntersection(paths[i], paths[j])
#         print(intersection)
#         if intersection is not None:
#             x,y = intersection
#             if isFuture(paths[i], x, y) and isFuture(paths[j], x, y):
#                 if lowBound <= x <= highBound and lowBound <= y <= highBound:
#                     res += 1
#             else:
#                 print('is past')

# print(res)

N = 300
# print(N)

from z3 import *

ts = [Int('t' + str(i)) for i in range(N)]
p1 = Int('p1')
p2 = Int('p2')
p3 = Int('p3')
v1 = Int('v1')
v2 = Int('v2')
v3 = Int('v3')
s = Solver()
for i, path in enumerate(paths):
    t = ts[i]
    px,py,pz,vx,vy,vz = path
    eq1 = px + vx*t - p1 - v1*t
    eq2 = py + vy*t - p2 - v2*t
    eq3 = pz + vz*t - p3 - v3*t
    s.add(eq1 == 0)
    s.add(eq2 == 0)
    s.add(eq3 == 0)

# for i in t

print('Solving constraints')
print(s.check())
m = s.model()
for d in m.decls():
    print(f'{d.name()} = {m[d]}')
print(m[p1].as_long() + m[p2].as_long() + m[p3].as_long())