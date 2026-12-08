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

def build_grid(input_file):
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
    nodes_per_side = int(math.sqrt(len(grid)))
    # find corners
    corners = []
    for k, v in grid.items():
        if len(v) == 2:
            corners.append(k)
    return grid, nodes_per_side, corners

def find_walls(adjacent_corners):
    walls = []
    for k, v in adjacent_corners.items():
        if (k, v[0]) not in walls and (v[0], k) not in walls:
            walls.append((k, v[0]))
        if (k, v[1]) not in walls and (v[1], k) not in walls:
            walls.append((k, v[1]))
    return walls

def orient(fixed_points, fixed_point_distances, corners, corner_distances, adjacent_corners, walls):
    corner_locations = {}

    top = min(fixed_points.items(), key=lambda x: x[1][1])
    left = min(fixed_points.items(), key=lambda x: x[1][0])
    bottom = max(fixed_points.items(), key=lambda x: x[1][1])
    right = max(fixed_points.items(), key=lambda x: x[1][0])
    # print(f'top: {top}')
    # print(f'bottom: {bottom}')
    # print(f'left: {left}')
    # print(f'right: {right}')

    # in an obtuse triangle there can be two exceptional points, top-and-left-most and bottom-and-right-most, but should be fine to just pick one? 
    exceptional_point = None
    first, opposite, third, fourth = '', '', '', ''
    if top == left:
        exceptional_point = top
        first = 'top-left'
        opposite = 'bottom-right'
    elif top == right:
        exceptional_point = top
        first = 'top-right'
        opposite = 'bottom-left'
    elif bottom == left:
        exceptional_point = bottom
        first = 'bottom-left'
        opposite = 'top-right'
    elif bottom == right:
        exceptional_point = bottom
        first = 'bottom-right'
        opposite = 'top-left'

    # find the corner that an exceptional point is closer to than other two points
    exceptional_corner = None
    for i, corner in enumerate(corners):
        dists_to_points = [corner_distances[i][1], corner_distances[i][2], corner_distances[i][3]]
        # print(f'corner: {corner}, dists: {dists_to_points}')
        if min(dists_to_points) == dists_to_points[exceptional_point[0] - 1]: # hacky
            print(f'{corner} is the {first} corner, {exceptional_point} is the closest fixed point to it')
            exceptional_corner = corner
            corner_locations[first] = corner

    # find opposite corner
    opposite_corner = None
    for corner in corners:
        if corner is not exceptional_corner and corner not in adjacent_corners[exceptional_corner]:
            opposite_corner = corner
            break
    print(f'opposite corner: {opposite_corner}, {opposite}')
    corner_locations[opposite] = corner

    # find remaining corners
    third_corner = None
    other_corners = [(corner, corner_distances[i]) for i, corner in enumerate(corners) if corner is not exceptional_corner and corner is not opposite_corner]
    other_points = [point for point in fixed_points.items() if point != exceptional_point]
    print(f'other corners: {[c[0] for c in other_corners]}, other points: {other_points}')
    # excluding the exceptional point, find the remaining point with lowest y-value. find the corner it's closer to than the other point.
    higher_point = min(other_points, key=lambda x: x[1][1])
    print(f'higher point: {higher_point}')
    for corner, dists in other_corners:
        if min(dists[other_points[0][0]], dists[other_points[1][0]]) == dists[higher_point[0]]:
            if opposite == 'top-right' or first == 'top-right': # looking for top-left, fourth corner will be bottom right
                third = 'top-left'
                fourth = 'bottom-right'
            else: # looking for top-right, fourth corner will be bottom left
                third = 'top-right'
                fourth = 'bottom-left'
            print(f'other top corner: {corner}, {third}')    
            corner_locations[third] = corner
            fourth_corner = [x[0] for x in other_corners if x[0] != corner][0]
            print(f'fourth corner: {fourth_corner}, {fourth}')
            corner_locations[fourth] = fourth_corner

    print(f'corner_locations: {corner_locations}')
    oriented_walls = {
        'top': (corner_locations['top-left'], corner_locations['top-right']),
        'bottom': (corner_locations['bottom-left'], corner_locations['bottom-right']),
        'left': (corner_locations['top-left'], corner_locations['bottom-left']),
        'right': (corner_locations['top-right'], corner_locations['bottom-right']),
    }
    print(f'oriented walls: {oriented_walls}')
    return corner_locations, oriented_walls

def get_coords(id, corner_distance_dict, corner_locations, side_length, top_left_coords):
    top_corners = (corner_locations['top-left'], corner_locations['top-right'])
    total_dist = corner_distance_dict[top_corners[0]][id] + corner_distance_dict[top_corners[1]][id]
    y_dist = (total_dist - side_length) // 2

    left_corners = (corner_locations['top-left'], corner_locations['bottom-left'])
    total_dist = corner_distance_dict[left_corners[0]][id] + corner_distance_dict[left_corners[1]][id]
    x_dist = (total_dist - side_length) // 2

    return (top_left_coords[0] + x_dist, top_left_coords[1] + y_dist)

def part1(input_file):
    grid, nodes_per_side, corners = build_grid(input_file)
    target_dist = nodes_per_side - 1
    # now find the id that the corners are all target_dist away from
    corner_distances = []
    for corner in corners:
        corner_distances.append(find_distances(corner, grid))
    # get the ids that are target_dist away from each corner
    target_ids = []
    for corner_distance in corner_distances:
        target_ids.append(set([id for id, dist in corner_distance.items() if dist == target_dist]))
    common = target_ids[0].intersection(*target_ids[1:])
    return list(common)[0]

def part2(input_file):
    grid, nodes_per_side, corners = build_grid(input_file)
    side_length = nodes_per_side - 1
    fixed_points = {
        1: (47, 30), # mid x, lowest y: top center
        2: (29, 59), # lowest x, highest y: bottom left
        3: (56, 35), # highest x, mid y: right center
    }
    corner_distances = []
    for i, corner in enumerate(corners):
        corner_distances.append(find_distances(corner, grid))
        # print(f'corner {corner} is {corner_distances[i][1]} from 1, {corner_distances[i][2]} from 2, {corner_distances[i][3]} from 3.')
    fixed_point_distances = {
        1: [(corner, corner_distances[i][1]) for i, corner in enumerate(corners)],
        2: [(corner, corner_distances[i][2]) for i, corner in enumerate(corners)],
        3: [(corner, corner_distances[i][3]) for i, corner in enumerate(corners)],
    }
    print(f'fixed_point_distances: {fixed_point_distances}')
    # if point 1 is 17 steps from corner 776, and 31 steps from corner 1347, and those two corners share an x-axis, and the distance between them is 40,
    # then 17 + 31 - 40 = point 1 is 8/2 steps in the y-direction off of that axis?
    # 17 - 4 = 13, 31 - 4 = 27, 13 + 27 = 40.
    
    # find which corners are adjacent to each other
    adjacent_corners = {}
    for i, corner in enumerate(corners):
        adjacents = [k for k, v in corner_distances[i].items() if v == side_length and k in corners]
        adjacent_corners[corner] = adjacents
    # print(f'adjacent_corners: {adjacent_corners}')
    pass

    # find walls. wall score can be sum of point's dist to both corners. topmost will have lower distance to top wall than other two points.
    walls = find_walls(adjacent_corners)
    # print(f'walls: {walls}')
    corner_locations, oriented_walls = orient(fixed_points, fixed_point_distances, corners, corner_distances, adjacent_corners, walls)

    # find coordinates of corners: take a point and measure its distance from top wall and left wall.
    # then subtract those values from its coordinates, and we should have coordinates of top left corner?
    corner_distance_dict = {}
    for i, corner in enumerate(corners):
        corner_distance_dict[corner] = corner_distances[i]

    top_corners = oriented_walls['top']
    total_dist_from_top_to_point_1 = corner_distance_dict[top_corners[0]][1] + corner_distance_dict[top_corners[1]][1]
    total_y_offset = (total_dist_from_top_to_point_1 - side_length) // 2

    left_corners = oriented_walls['left']
    total_dist_from_left_to_point_1 = corner_distance_dict[left_corners[0]][1] + corner_distance_dict[left_corners[1]][1]
    total_x_offset = (total_dist_from_left_to_point_1 - side_length) // 2

    top_left_coords = (fixed_points[1][0] - total_x_offset, fixed_points[1][1] - total_y_offset)
    print(f'top_left_coords: {top_left_coords}')

    coords_of_2026 = get_coords(2026, corner_distance_dict, corner_locations, side_length, top_left_coords)
    print(f'coords of id 2026: {coords_of_2026[0]},{coords_of_2026[1]}')

print('part 1:', part1('inputs/6.txt'))
print('part 2:', part2('inputs/6.txt'))
