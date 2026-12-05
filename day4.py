import itertools

colors = 'roygbv'

def compare(pattern, barcode):
    for i, symbol in enumerate(barcode):
        if symbol != '?' and symbol != pattern[i]:
            return False
    return True

def find_match(barcode):
    if all(x == '?' for x in barcode):
        return 1
    symbols = set()
    for symbol in barcode:
        if symbol in colors:
            symbols.add(symbol)
    for length in range(1, len(barcode)+1):
        patterns = itertools.product(symbols, repeat=length)
        for pattern in patterns:
            new_barcode = ''
            while len(new_barcode) < len(barcode):
                new_barcode += ''.join(pattern)
            if compare(new_barcode, barcode):
                return length

def part1(input_file):
    f = open(input_file, 'r').read().splitlines()
    # minimum number of instructions is the number of distinct symbols in the label
    # take every product of the distinct symbols and brute force?
    required_instructions = 0
    for barcode in f:
        required_instructions += find_match(barcode)
    return required_instructions

def part2(input_file):
    f = open(input_file, 'r').read()
    barcode = ''.join(x for x in f if x != '\n')
    # start at 1, try different pattern lengths, compare the chunks of that length to each other till one length works, bail early
    for length in range(1, len(barcode) + 1):
        compatible = True
        idx = 0
        tester = barcode[idx:idx+length]
        while True:
            chunk = barcode[idx:min(idx + length, len(barcode))] # chunk might be shorter than pattern we're testing
            # check for compatibility, then fill in the tester with any concrete characters from the chunk.
            for i, c in enumerate(chunk):
                if c != tester[i] and tester[i] != '?' and c != '?':
                    compatible = False
            new_tester = []
            for i, c in enumerate(chunk):
                if c != '?':
                    new_tester.append(c)
                elif tester[i] != '?':
                    new_tester.append(tester[i])
                else:
                    new_tester.append('?')
            tester = ''.join(new_tester)
            idx += length
            if idx >= len(barcode) or not compatible:
                break
        if compatible:
            return length
    
print('part 1:', part1('inputs/4.txt'))
print('part 2:', part2('inputs/4.txt'))
