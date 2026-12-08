import re

def simplify(input_file):
    _instructions = open('inputs/7.txt', 'r').read().splitlines()
    patterns = [
        r'(\w+) is at (\d+),(\d+)',
        r'(\w+) is ([+\-]\d+),([+\-]\d+) from (\w+)',
        r'(\w+) is between (\w+) and (\w+)',
    ]
    instructions = []
    coordinates = {}
    for instruction in _instructions:
        for i, pattern in enumerate(patterns):
            _match = re.match(pattern, instruction)
            if _match:
                match i:
                    case 0:
                        instructions.append((_match.group(1), int(_match.group(2)), int(_match.group(3))))
                    case 1:
                        instructions.append((_match.group(1), int(_match.group(2)), int(_match.group(3)), _match.group(4)))
                    case 2:
                        instructions.append((_match.group(1), _match.group(2), _match.group(3)))
                break

    # is-ats are already solved. froms can be solved if their target is an is-at.
    # is-betweens can be solved if both targets are is-at.
    while True:
        found_something = False
        for i in instructions:
            if i[0] in coordinates:
                continue
            elif len(i) == 3 and isinstance(i[1], int): # is-at instruction
                coordinates[i[0]] = (i[1], i[2])
                found_something = True
            elif len(i) == 4: # from instruction
                target = i[3]
                if target in coordinates:
                    new_location = (coordinates[target][0] + i[1], coordinates[target][1] + i[2])
                    coordinates[i[0]] = new_location
                    found_something = True
            elif len(i) == 3 and isinstance(i[1], str): # between instruction
                target1, target2 = i[1], i[2]
                if target1 in coordinates and target2 in coordinates:
                    new_x = (coordinates[target1][0] + coordinates[target2][0]) // 2
                    new_y = (coordinates[target1][1] + coordinates[target2][1]) // 2
                    coordinates[i[0]] = (new_x, new_y)
                    found_something = True
                if i[0] in coordinates and (target1 in coordinates or target2 in coordinates):
                    present, missing = None, None
                    if coordinates.get(target1):
                        present, missing = target1, target2
                    else:
                        present, missing = target2, target1
                    print(f'present_coord: {present}')
                    # i[0] is the one between, so we need to take outer, subtract middle, then subtract the difference from middle again
                    x_diff = (coordinates[present][0] - coordinates[i[0]][0])
                    y_diff = (coordinates[present][1] - coordinates[i[0]][1])
                    new_location = coordinates[i[0]][0] - x_diff, coordinates[i[0]][1] - y_diff
                    coordinates[missing] = new_location
                    found_something = True
                    print(f'i[0]: {i[0]}, {coordinates[i[0]]} / present: {present}, {coordinates[present]} / missing: {missing}, {coordinates[missing]}')
            else:
                print(f'bad instruction: {i}')
                exit(1)
        if not found_something:
            break
    return coordinates

def part1(input_file):
    return simplify(input_file).get('SHOVEL')

def part2(input_file):
    return simplify(input_file).get('X')

print('part 1:', part1('inputs/7.txt'))
print('part 2:', part2('inputs/7.txt'))