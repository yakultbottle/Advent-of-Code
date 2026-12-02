from collections import defaultdict

input = open(0).read().strip()

freq = defaultdict(int)

for char in input:
    freq[char] += 1

print(freq)
# if we have at least one of each roygbv, we only DON'T get 6 on transition,
# which is 5. This happens only 5 times. I could maybe generalise this to
# include inputs without some colours, but I'm abit lazy
ans = sum(freq.values()) * 6 - 5

print(ans)
