input = open(0).read().strip()

string = "roygbv"
lookup = {s: i for i, s in enumerate(string)}
n = len(string)
curr = 0

ans = 0
for char in input:
    next = lookup[char]
    if next == curr:
        ans += n
    else:
        ans += (next - curr) % n
    curr = next
print(ans)
