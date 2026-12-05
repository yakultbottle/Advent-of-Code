from abc import ABC, abstractmethod
from collections import deque

input = open(0).read().strip().split()

class Op(ABC):
    @abstractmethod
    def apply(self, num):
        return something

class Append(Op):
    def __init__(self, val: int):
        self.val = val

    def apply(self, num: int):
        if len(str(num)) == 4:
            return num
        return num * 10 + self.val

class Mult(Op):
    def __init__(self, val: int):
        self.val = val

    def apply(self, num: int):
        after = num * self.val
        if len(str(after)) > 4:
            return num
        return after

class Div(Op):
    def __init__(self, val: int):
        self.val = val

    def apply(self, num: int):
        return num // self.val

class Replace(Op):
    def __init__(self, frm: int, to: int):
        self.frm = str(frm)
        self.to = str(to)

    def apply(self, num: int):
        string = list(str(num))
        for i in range(len(string)):
            if string[i] == self.frm:
                string[i] = self.to
        return int("".join(string))

class Oct(Op):
    def apply(self, num: int):
        after = int(oct(num)[2:])
        if len(str(after)) > 4:
            return num
        return after

class Bksp(Div):
    def __init__(self):
        self.val = 10

operations = []
for block in input:
    if block[1:-1] == "oct":
        operation = Oct()
    elif block[1:-1] == "bksp":
        operation = Bksp()
    elif len(block) == 3:
        operation = Append(int(block[1]))
    elif len(block) == 6:
        operation = Replace(int(block[1]), int(block[-2]))
    elif block[1] == "*":
        operation = Mult(int(block[2]))
    elif block[1] == "/":
        operation = Div(int(block[2]))
    else:
        print(block)
        assert False

    operations.append(operation)

frontier = deque([0])
seen = set()
while frontier:
    value = frontier.popleft()

    for op in operations:
        after = op.apply(value)

        if after in seen:
            continue

        seen.add(after)
        frontier.append(after)

print(sum(seen))
