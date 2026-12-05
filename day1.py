import math

def solve(input_file):
    count = {}
    ids = [int(x) for x in open(input_file, 'r').readlines()]
    for id in ids:
        if not count.get(id):
            count[id] = 1
        else:
            count[id] += 1
    def part1():
        top3 = sorted(count.items(), key=lambda x: x[1], reverse=True)[:3]
        return math.prod([x[0] for x in top3])
    def part2():
        top3 = sorted(count.items(), key=lambda x: x[1])[:3]
        return math.prod([x[0] for x in top3])
    print('day 1')
    print('part 1:', part1())
    print('part 2:', part2())

if __name__ == '__main__':
    solve('inputs/1.txt')
