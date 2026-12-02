from collections import defaultdict

input = list(map(int, open(0).read().strip().split("\n")))

freq = defaultdict(int)
for num in input:
    freq[num] += 1

arr = sorted(freq.items(), key=lambda x: x[1], reverse=True)

ans = 1
for i in range(3):
    ans *= arr[i][0]
print(ans)
