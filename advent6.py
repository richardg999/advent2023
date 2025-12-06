f = open('advent6.in')

time_line = f.readline().strip()
distance_line = f.readline().strip()
times = list(time_line.split()[1:])
distances = list(distance_line.split()[1:])

N = len(times)
time = ""
distance = ""
for i in range(N):
    time += times[i]
    distance += distances[i]
time = int(time)
distance = int(distance)
ways = 0
for j in range(1, time):
    speed = j
    if speed * (time-j) > distance:
        ways += 1
print(ways)


# res = 1
# for i in range(N):
#     time = times[i]
#     distance = distances[i]
#     ways = 0
#     for j in range(1, time):
#         speed = j
#         if speed * (time-j) > distance:
#             ways += 1
#     print(ways)
#     res *= ways
# print(res)