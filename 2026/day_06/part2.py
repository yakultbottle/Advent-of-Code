from collections import defaultdict, deque
import os
import z3

input = open(0).read().strip().split("\n")

IS_TEST = "EXAMPLE" in os.environ
if IS_TEST:
    coordinates = {
        1: (11, 20),
        2: (10, 22),
        3: (12, 20),
    }
    goal = '7'
else:
    coordinates = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }
    goal = '2026'

adj_list = defaultdict(list)
for line in input:
    id, rest = line.split("-")
    connections = rest.split(",")

    for connection in connections:
        adj_list[id].append(connection)
        adj_list[connection].append(id)

distances = [0] * 3

frontier = deque([(goal, 0)])
seen = set([goal])
while frontier:
    curr, steps = frontier.popleft()

    for neighbour in adj_list[curr]:
        if neighbour in seen:
            continue
        seen.add(neighbour)

        if neighbour == '1':
            distances[0] = steps + 1
        elif neighbour == '2':
            distances[1] = steps + 1
        elif neighbour == '3':
            distances[2] = steps + 1

        frontier.append((neighbour, steps + 1))

solver = z3.Solver()
x, y = z3.Int('x'), z3.Int('y')

for i, dist in enumerate(distances):
    solver.add(z3.Abs(x - coordinates[i + 1][0]) + z3.Abs(y - coordinates[i + 1][1]) == dist)

if solver.check() == z3.sat:
    model = solver.model()
    print(model)
else:
    print(":(")

solutions = []

while solver.check() == z3.sat:
    model = solver.model()

    x_value = model.eval(x, model_completion=True).as_long()
    y_value = model.eval(y, model_completion=True).as_long()

    solutions.append((x_value, y_value))

    solver.add(
        z3.Or(x != x_value, y != y_value)
    )

# for solution in sorted(solutions):
#     print(solution)
print(f"Solutions: {len(solutions)}")
