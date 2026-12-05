import copy
import itertools
import re

class Microwave:
    def __init__(self, buttons):
        self.buttons = []
        patterns = [
            (r'\[(\d)\]', 'add'),
            (r'\[\*(\d)\]', 'multiply'),
            (r'\[/(\d)\]', 'divide'),
            (r'\[(\d)->(\d)\]', 'substitute'),
            (r'\[oct\]', 'octal'),
            (r'\[bksp\]', 'backspace'),
        ]
        for pattern in patterns:
            button_matches = re.finditer(pattern[0], buttons)
            for button_match in button_matches:
                p1 = None
                p2 = None
                n = len(button_match.groups())
                if n > 0:
                    p1 = int(button_match.group(1))
                if n > 1:
                    p2 = int(button_match.group(2))
                self.buttons.append(Button(pattern[1], p1, p2))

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
        new_value = int(str(input) + str(self.p1))
        if len(str(new_value)) < 5:
            return new_value
        else:
            return input
    def multiply(self, input):
        new_value = input * self.p1
        if len(str(new_value)) < 5:
            return new_value
        else:
            return input
    def divide(self, input):
        return input // self.p1
    def substitute(self, input):
        return int(str(input).replace(str(self.p1), str(self.p2)))
    def octal(self, input):
        new_value = int(oct(input)[2:])
        if len(str(new_value)) < 5:
            return new_value
        else:
            return input
    def backspace(self, input):
        return 0 if len(str(input)) < 2 else int(str(input)[:-1])

def part1(input_file):
    f = open(input_file, 'r').read()
    # f = '[9] [*9] [/2] [1->9] [oct] [bksp]'
    microwave = Microwave(f)
    numbers = set()
    for combo in itertools.product(microwave.buttons, repeat=3):
        display = 0
        for button in combo:
            display = button.push(display)
        numbers.add(display)
    print(numbers)
    return sum(numbers)

def part2(input_file):
    f = open(input_file, 'r').read()
    # f = '[9] [*9] [/2] [1->9] [oct] [bksp]'
    microwave = Microwave(f)
    numbers = set()
    # start from 0, hit every button. if the result has never been seen before, add it to numbers and the queue to have all buttons pushed on it.
    queue = [0]
    while len(queue) > 0:
        num = queue.pop()
        for i in range(len(microwave.buttons)):
            new_num = microwave.buttons[i].push(num)
            if new_num not in numbers:
                numbers.add(new_num)
                queue.append(new_num)

    return sum(numbers)
    
print('part 1:', part1('inputs/5.txt'))
print('part 2:', part2('inputs/5.txt'))
