
def indexes_of(value, target):
    indexes = []
    for i, v in enumerate(target):
        if v == value:
            indexes.append(i)
    return indexes

def rotate_right(x_change, y_change):
    # if i'm going right and down, i need to go down and left: x pos, y pos. if i'm going down and left, i need to go left and up.
    # left and up, up and right. up and right, right and down. magnitudes always switch x/y.
    if x_change > 0: # right
        if y_change > 0: # down
            return -abs(y_change), abs(x_change) # left and down
        else: # up
            return abs(y_change), abs(x_change) # right and down
    else: # left
        if y_change > 0: # down
            return -abs(y_change), -abs(x_change) # left and up
        else: # up
            return abs(y_change), -abs(x_change) # right and up


def part1(input_file):
    f = open(input_file, 'r')
    forest = []
    for line in f:
        row = list(line.strip())
        forest.append(row)
    # print(forest)
    squares = 0
    for y in range(len(forest)):
        for x in range(len(forest[y])):
            if forest[y][x] == '#':
                # look at all other trees in row
                other_trees = indexes_of('#', forest[y])
                other_trees = [tree for tree in other_trees if tree > x] # filter out trees earlier in the row and the current one
                for tree in other_trees:
                    # need to check x and other tree in the y direction
                    distance = tree - x
                    if y + distance >= len(forest):
                        continue
                    if forest[y + distance][x] == '#' and forest[y + distance][tree] == '#':
                        squares += 1
    return squares

def part2(input_file):
    f = open(input_file, 'r')
    forest = []
    for line in f:
        row = list(line.strip())
        forest.append(row)
    squares = 0
    # rotated squares still have same side lengths. from each tree, to each second tree, see if you can rotate 90 degrees, do the same x/y change, hit a third tree, then do the same thing and hit a fourth tree.
    # and we only have to worry about squares down 0 or more rows, and to the right. every square will have a top-then-leftmost corner.
    # but when you have to reach down to other rows of later columns, doing it iteratively becomes annoying. better with just coordinates.
    coords = []
    for y in range(len(forest)):
        for x in range(len(forest[y])):
            if forest[y][x] == '#':
                coords.append((x,y))
    for coord in coords:
        x, y = coord
        second_trees = [candidate for candidate in coords if candidate[0] > x and candidate[1] >= y]
        for second_tree in second_trees:
            x_change = second_tree[0] - x
            y_change = second_tree[1] - y
            x_change, y_change = rotate_right(x_change, y_change)
            third_tree = (second_tree[0] + x_change, second_tree[1] + y_change)
            if third_tree in coords:
                # do it again
                x_change, y_change = rotate_right(x_change, y_change)
                fourth_tree = (third_tree[0] + x_change, third_tree[1] + y_change)
                if fourth_tree in coords:
                    # print(f'square at {coord}, {second_tree}, {third_tree}, {fourth_tree}')
                    squares += 1
    return squares

    
print('part 1:', part1('inputs/3.txt'))
print('part 2:', part2('inputs/3.txt'))
