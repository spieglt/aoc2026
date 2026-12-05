import copy
import itertools
import re

class Microwave:
    def __init__(self):
        self.display = 0
        self.buttons = []

class Button:
    def __init__(self, desc, p1, p2):
        self.desc = desc
        self.p1 = p1
        self.p2 = p2
        match self.desc:
            case 'add':
                self.push = self.add
            case 'multiply':
                self.push = self.multiply
            case 'divide':
                self.push = self.divide
            case 'substitute':
                self.push = self.substitute
            case 'octal':
                self.push = self.octal
            case 'backspace':
                self.push = self.backspace

    def __repr__(self):
        return f'({self.desc}, {self.p1}, {self.p2})'

    def add(self, input):
        return int(str(input) + str(self.p1))
    def multiply(self, input):
        return input * self.p1
    def divide(self, input):
        return input // self.p1
    def substitute(self, input):
        return int(str(input).replace(str(self.p1), str(self.p2)))
    def octal(self, input):
        return int(oct(input)[2:])
    def backspace(self, input):
        return 0 if len(str(input)) < 2 else int(str(input)[:-1])

def part1(input_file):
    f = open(input_file, 'r').read()
    # f = '[9] [*9] [/2] [1->9] [oct] [bksp]'
    microwave = Microwave()
    patterns = [
        (r'\[(\d)\]', 'add'),
        (r'\[\*(\d)\]', 'multiply'),
        (r'\[/(\d)\]', 'divide'),
        (r'\[(\d)->(\d)\]', 'substitute'),
        (r'\[oct\]', 'octal'),
        (r'\[bksp\]', 'backspace'),
    ]
    for pattern in patterns:
        button_matches = re.finditer(pattern[0], f)
        for button_match in button_matches:
            p1 = None
            p2 = None
            n = len(button_match.groups())
            if n > 0:
                p1 = int(button_match.group(1))
            if n > 1:
                p2 = int(button_match.group(2))
            microwave.buttons.append(Button(pattern[1], p1, p2))

    numbers = set()

    for combo in itertools.product(microwave.buttons, repeat=3):
        microwave.display = 0
        for button in combo:
            microwave.display = button.push(microwave.display)
        numbers.add(microwave.display)
    return sum(numbers)

def part2(input_file):
    pass
    
print('part 1:', part1('inputs/5.txt'))
print('part 2:', part2('inputs/5.txt'))
