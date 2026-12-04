input = list(map(list, open(0).read().strip().split("\n")))

def equals(og: list[str], new: list[str]):
    n = len(og)

    if len(new) != n:
        print("unequal strings")
        return False

    for i in range(n):
        if og[i] == "?":
            if new[i] != "?":
                og[i] = new[i]
        elif new[i] != "?" and og[i] != new[i]:
            return False

    return True

count = 0
for line in input:
    chars = set(line)
    chars.discard("?")
    n = len(line)
    instructions = max(1, len(chars))

    while instructions <= n:
        reference = line[:instructions]
        ok = True

        for j in range(instructions, n, instructions):
            if j + instructions > n:
                if not equals(reference[:n - j], line[j:n]):
                    ok = False
                    break
            elif not equals(reference, line[j:j + instructions]):
                ok = False
                break

        if ok:
            count += instructions
            break

        instructions += 1

print(count)
