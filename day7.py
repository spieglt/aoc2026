import pprint
import re

def build_instructions(input_file):    
    _instructions = open(input_file, 'r').read().splitlines()
    patterns = [
        r'(\w+) is at (\d+),(\d+)',
        r'(\w+) is ([+\-]\d+),([+\-]\d+) from (\w+)',
        r'(\w+) is between (\w+) and (\w+)',
    ]
    instructions = []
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
    return instructions


def get_aliases(instructions):
    aliases = []
    for i, instruction in enumerate(instructions):
        inst_set = set(instruction)
        rest = instructions[:i] + instructions[i+1:]
        for other_instruction in rest:
            other_inst_set = set(other_instruction)
            if len(inst_set - other_inst_set) == 1 and len(other_inst_set - inst_set) == 1:
                # print(f'found duplicates: {instruction}, {other_instruction}')
                alias_a = (inst_set - other_inst_set).pop()
                alias_b = (other_inst_set - inst_set).pop()
                aliases.append((alias_a, alias_b))
                # print(f'aliased: {alias_a}, {alias_b}')
    return aliases

def simplify(instructions, coordinates):
    # is-ats are already solved. froms can be solved if their target is an is-at.
    # is-betweens can be solved if both targets are is-at.
    while True:
        found_something = False
        for i in instructions:
            if len(i) == 3 and isinstance(i[1], int) and i[0] not in coordinates: # is-at instruction
                coordinates[i[0]] = (i[1], i[2])
                found_something = True
            elif len(i) == 4: # from instruction
                target = i[3]
                if target in coordinates and i[0] not in coordinates:
                    new_location = (coordinates[target][0] + i[1], coordinates[target][1] + i[2])
                    coordinates[i[0]] = new_location
                    found_something = True
                elif i[0] in coordinates and target not in coordinates:
                    new_location = (coordinates[i[0]][0] - i[1], coordinates[i[0]][1] - i[2])
                    coordinates[target] = new_location
                    found_something = True
                    # print(f'found reverse: {i}, all instructions: {len(instructions)}, have: {len(coordinates)}')
            elif len(i) == 3 and isinstance(i[1], str): # between instruction
                target1, target2 = i[1], i[2]
                if target1 in coordinates and target2 in coordinates and i[0] not in coordinates:
                    new_x = (coordinates[target1][0] + coordinates[target2][0]) // 2
                    new_y = (coordinates[target1][1] + coordinates[target2][1]) // 2
                    coordinates[i[0]] = (new_x, new_y)
                    found_something = True
                if i[0] in coordinates and ((target1 in coordinates) ^ (target2 in coordinates)):
                    present, missing = None, None
                    if coordinates.get(target1):
                        present, missing = target1, target2
                    else:
                        present, missing = target2, target1
                    # print(f'present_coord: {present}')
                    # i[0] is the one between, so we need to take outer, subtract middle, then subtract the difference from middle again
                    x_diff = (coordinates[present][0] - coordinates[i[0]][0])
                    y_diff = (coordinates[present][1] - coordinates[i[0]][1])
                    new_location = coordinates[i[0]][0] - x_diff, coordinates[i[0]][1] - y_diff
                    coordinates[missing] = new_location
                    found_something = True
                    # print(f'i[0]: {i[0]}, {coordinates[i[0]]} / present: {present}, {coordinates[present]} / missing: {missing}, {coordinates[missing]}')
            elif i[0] in coordinates:
                continue
            else:
                print(f'bad instruction: {i}')
                exit(1)
        if not found_something:
            break
    return coordinates

def get_counts(instructions, coordinates):
    count = 0
    for instruction in instructions:
        if instruction[0] not in coordinates:
            # print(f'missing {instruction}')
            # for p in instruction:
            #     if p in coordinates:
            #         print(f'FOUND ONE: {p}')
            count += 1
    print(f'all instructions: {len(instructions)}, missing: {count}, have: {len(coordinates)}')

def replace_aliases(instructions, coordinates):
    # look through every missing instruction, find those that we have coords for, replace all its aliases with the one that has coords,
    # then simplify again, then repeat
    
    known_coords = []
    missing = [instruction for instruction in instructions if instruction[0] not in coordinates]
    for m in missing:
        for i in m:
            if i in coordinates:
                known_coords.append(i)

    aliases = get_aliases(instructions)
    known_coords_with_aliases = {}
    for alias in aliases:
        for known_coord in known_coords:
            if known_coord in alias:
                other_coord = alias[0] if alias[0] is not known_coord else alias[1]
                # print(f'known_coord: {known_coord}, other_coord: {other_coord}')
                if known_coord in known_coords_with_aliases:
                    known_coords_with_aliases[known_coord].add(other_coord)
                elif other_coord in known_coords_with_aliases:
                    known_coords_with_aliases[other_coord].add(known_coord)
                else:
                    # print(f'{known_coord} is not {other_coord}')
                    known_coords_with_aliases[known_coord] = set()
                    known_coords_with_aliases[known_coord].add(other_coord)
                # print(f'we have coord for alias {alias}')
    # dedup
    for k in known_coords_with_aliases:
        if k in known_coords_with_aliases[k]:
            known_coords_with_aliases[k].remove(k)
    print(f'known_coords_with_aliases: {known_coords_with_aliases}')

    instructions = [list(i) for i in instructions]
    for real_name, _aliases in known_coords_with_aliases.items():
        for alias in _aliases:
            for i, instruction in enumerate(instructions):
                instructions[i] = [real_name if term == alias else term for term in instruction]
    return instructions

def part1(input_file):
    instructions = build_instructions(input_file)
    coordinates = simplify(instructions, {})
    return coordinates.get('SHOVEL')

def part2(input_file):
    instructions = build_instructions(input_file)
    coordinates = simplify(instructions, {})

    get_counts(instructions, coordinates)

    for _ in range(5):
        instructions = replace_aliases(instructions, coordinates)
        coordinates = simplify(instructions, coordinates)
        get_counts(instructions, coordinates)
        print(f'aliases: {get_aliases(instructions)}')

    missing = [instruction for instruction in instructions if instruction[0] not in coordinates]
    print('missing:')
    for m in missing:
        print(m)
        for t in m:
            if t in coordinates:
                print(f'GOT ONE: {t}')

    return coordinates.get('X')

print('part 1:', part1('inputs/7.txt'))
print('part 2:', part2('inputs/7.txt'))


    # more_aliases = get_aliases(instructions)
    # print(f'more aliases: {more_aliases}')
    # # consolidate aliases
    # alias_dict = {}
    # for alias_pair in more_aliases:
    #     if alias_pair[0] in alias_dict:
    #         alias_dict[alias_pair[0]].add(alias_pair[1])
    #     elif alias_pair[1] in alias_dict:
    #         alias_dict[alias_pair[1]].add(alias_pair[0])
    #     else:
    #         alias_dict[alias_pair[0]] = set()
    #         alias_dict[alias_pair[0]].add(alias_pair[1])
    # print(f'aliases dict: {alias_dict}')

    # for real_name, aliases in alias_dict.items():
    #     for alias in aliases:
    #         for i, instruction in enumerate(instructions):
    #             instructions[i] = [real_name if term == alias else term for term in instruction]

    # # crunch again
    # coordinates = simplify(instructions)
    # count = 0
    # for instruction in instructions:
    #     if instruction[0] not in coordinates:
    #         # print(f'missing {instruction}')
    #         # for p in instruction:
    #         #     if p in coordinates:
    #         #         print(f'FOUND ONE: {p}')
    #         count += 1
    # print(f'all instructions: {len(instructions)}, missing: {count}, have: {len(coordinates)}')


    # more_aliases = get_aliases(instructions)
    # print(f'more aliases: {more_aliases}')

    # # CONSOLIDATE AGAIN
    # alias_dict = {}
    # for alias_pair in more_aliases:
    #     if alias_pair[0] in alias_dict:
    #         alias_dict[alias_pair[0]].add(alias_pair[1])
    #     elif alias_pair[1] in alias_dict:
    #         alias_dict[alias_pair[1]].add(alias_pair[0])
    #     else:
    #         alias_dict[alias_pair[0]] = set()
    #         alias_dict[alias_pair[0]].add(alias_pair[1])
    # print(f'aliases dict: {alias_dict}')

    # for real_name, aliases in alias_dict.items():
    #     for alias in aliases:
    #         for i, instruction in enumerate(instructions):
    #             instructions[i] = [real_name if term == alias else term for term in instruction]
    # # crunch again
    # coordinates = simplify(instructions)
    # count = 0
    # for instruction in instructions:
    #     if instruction[0] not in coordinates:
    #         print(f'missing {instruction}')
    #         for p in instruction:
    #             if p in coordinates:
    #                 print(f'FOUND ONE: {p}')
    #         count += 1
    # print(f'all instructions: {len(instructions)}, missing: {count}, have: {len(coordinates)}')
    # more_aliases = get_aliases(instructions)
    # print(f'more aliases: {more_aliases}')

    # in get_known_coordinates, can't just backtrack from x. need to take all missing instructions, look for all coordinates in their parts, and replace aliases, preferring those with coordinates?
    # currently we take only the ones directly reachable in reverse from x and find/deal with their aliases. this gets it backwards. we should find and deduplicate aliases for all ids in the missing instructions.
    # then try to backtrack from x?

    
# def get_known_coordinates(instructions, coordinates):
#     known_coords = []
#     missing = [instruction for instruction in instructions if instruction[0] not in coordinates]
#     x_instruction = None
#     for m in missing:
#         if m[0] == 'X':
#             x_instruction = m
#             break
#     instruction_queue = [x_instruction]
#     checked_instructions = set()
#     checked_instructions.add(x_instruction)
#     while len(instruction_queue) > 0:
#         current = instruction_queue.pop(0)
#         ids = [s for s in current if isinstance(s, str)]
#         for id in ids:
#             for instruction in missing:
#                 if id in instruction and instruction is not current and instruction not in checked_instructions:
#                     instruction_queue.append(instruction)
#                     checked_instructions.add(instruction)
#             if id in coordinates:
#                 # print(f'GOT ONE: {id}')
#                 known_coords.append(id)
#     return known_coords