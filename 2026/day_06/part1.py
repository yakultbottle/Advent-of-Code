from collections import defaultdict

input = open(0).read().strip().split("\n")

adj_list = defaultdict(list)
for line in input:
    id, rest = line.split("-")
    connections = rest.split(",")

    for connection in connections:
        adj_list[id].append(connection)
        adj_list[connection].append(id)

arr = adj_list.items()
frontier = [x[0] for x in arr if len(x[1]) < 4]
seen = set(frontier)

while frontier:
    temp = []
    while frontier:
        curr = frontier.pop()

        for neighbour in adj_list[curr]:
            if neighbour in seen:
                continue
            seen.add(neighbour)
            temp.append(neighbour)

    if len(temp) == 1:
        print(temp[0])
        break

    frontier = temp
