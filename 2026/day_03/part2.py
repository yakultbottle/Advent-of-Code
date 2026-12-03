grid = list(map(list, open(0).read().strip().split("\n")))

n = len(grid)

even = []
odd = []
hashes = set()

for y in range(n):
    for x in range(n):
        if grid[y][x] == "#":
            if (x + y) & 1:
                odd.append((x, y))
            else:
                even.append((x, y))
            hashes.add((x, y))

ans = 0
for i in range(len(even)):
    x, y = even[i]
    for j in range(i + 1, len(even)):
        nx, ny = even[j]
        dx, dy = nx - x, ny - y

        x1 = (x + nx - dy) // 2
        y1 = (y + ny + dx) // 2
        x2 = (x + nx + dy) // 2
        y2 = (y + ny - dx) // 2

        if (x1, y1) in hashes and (x2, y2) in hashes:
            ans += 1

for i in range(len(odd)):
    x, y = odd[i]
    for j in range(i + 1, len(odd)):
        nx, ny = odd[j]
        dx, dy = nx - x, ny - y

        x1 = (x + nx - dy) // 2
        y1 = (y + ny + dx) // 2
        x2 = (x + nx + dy) // 2
        y2 = (y + ny - dx) // 2

        if (x1, y1) in hashes and (x2, y2) in hashes:
            ans += 1

print(ans // 2)
