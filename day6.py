import math

test = '''7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3'''

def find_distances(corner, grid):
    queue = [(corner, 0)]
    dist_map = {corner: 0}
    while len(queue) > 0:
        node = queue.pop(0)
        neighbors = grid[node[0]]
        distance = node[1]
        for neighbor in neighbors:
            if neighbor not in dist_map:
                queue.append((neighbor, distance + 1))
                dist_map[neighbor] = distance + 1
            elif distance + 1 < dist_map[neighbor]:
                dist_map[neighbor] = distance + 1
    return dist_map

def part1(input_file):
    f = open(input_file, 'r').read().splitlines()
    # f = test.splitlines()
    grid = {}
    for line in f:
        [from_id, to_ids] = line.split('-')
        to_ids = to_ids.split(',')
        from_id = int(from_id)
        to_ids = [int(id) for id in to_ids]
        for to_id in to_ids:
            if from_id not in grid:
                grid[from_id] = {to_id}
            else:
                grid[from_id].add(to_id)
            if to_id not in grid:
                grid[to_id] = {from_id}
            else:
                grid[to_id].add(from_id)
    side_length = int(math.sqrt(len(grid)))
    target_dist = side_length - 1
    # find corners
    corners = []
    for k, v in grid.items():
        if len(v) == 2:
            corners.append(k)
    print(corners)
    # now find the id that the corners are all target_dist away from
    corner_distances = []
    for corner in corners:
        corner_distances.append(find_distances(corner, grid))
    # get the ids that are target_dist away from each corner
    target_ids = []
    for corner_distance in corner_distances:
        target_ids.append(set([id for id, dist in corner_distance.items() if dist == target_dist]))
    common = target_ids[0].intersection(*target_ids[1:])

def part2(input_file):
    
    pass

print('part 1:', part1('inputs/6.txt'))
print('part 2:', part2('inputs/6.txt'))
