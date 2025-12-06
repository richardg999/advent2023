# MAX_BLUE = 14
# MAX_RED = 12
# MAX_GREEN = 13

f = open('advent2.in')
res = 0
for line in f.readlines():
    line = line.strip()
    title, games = line.split(': ')
    title_num = int(title[5:])
    groups = games.split("; ")
    valid_game = True
    max_green = 0
    max_blue = 0
    max_red = 0
    for group in groups:
        cubes = group.split(', ')
        for cube in cubes:
            number, color = cube.split(' ')
            number = int(number)
            if color == "green":
                max_green = max(max_green, number)
            elif color == "blue":
                max_blue = max(max_blue, number)
            elif color == "red":
                max_red = max(max_red, number)
            else:
                assert(False)
            # limit = -1
            # if color == "green":
            #     limit = MAX_GREEN
            # elif color == "blue":
            #     limit = MAX_BLUE
            # elif color == "red":
            #     limit = MAX_RED
            # else:
            #     print(color)
            #     assert(False)
            # if number > limit:
            #     valid_game = False
    power = max_red * max_green * max_blue
    res += power
print(res)
