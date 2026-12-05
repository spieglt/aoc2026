
waypoints = list('roygbv')

def walk_to_furthest(position, options):
    position = waypoints.index(position)
    for dist in range(6, 0, -1):
        dest = waypoints[(dist + position) % 6]
        if options[dest] > 0:
            options[dest] -= 1
            return dest, dist

def walk(current_position, next_position):
    if current_position == next_position:
        return 6
    else:
        return ((waypoints.index(next_position) - waypoints.index(current_position)) % 6)

def part1(input_file):
    program = open(input_file, 'r').read().strip()
    # program = 'obbvb'
    position = 'r'
    distance = 0
    for instruction in program:
        distance += walk(position, instruction)
        position = instruction
    return distance

def part2(input_file):
    program = open(input_file, 'r').read().strip()
    # program = 'rybryb'
    options = { i: 0 for i in waypoints }
    for i in program:
        options[i] += 1
    position = 'r'
    distance = 0
    while not all(count == 0 for count in options.values()):
        dest, dist = walk_to_furthest(position, options)
        distance += dist
        position = dest
    return distance

print('part 1:', part1('inputs/2.txt'))
print('part 2:', part2('inputs/2.txt'))
