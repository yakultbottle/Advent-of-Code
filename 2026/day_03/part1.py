grid = list(map(list, open(0).read().strip().split("\n")))

n = len(grid)

def numSquares(x: int, y: int) -> int:
    count = 0
    for i in range(1, n):
        if not ((x + i) in range(n) and (y + i) in range(n)):
            break
        if grid[y][x + i] == "#" and grid[y + i][x] == "#" and grid[y + i][x + i] == "#":
            count += 1
    return count

ans = 0
for y in range(n):
    for x in range(n):
        if grid[y][x] == "#":
            ans += numSquares(x, y)
print(ans)
