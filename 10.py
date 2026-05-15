from itertools import combinations

nums = list(map(int, input().split()))

res = set()

for a, b, c in combinations(nums, 3):
    if a + b + c == 0:
        res.add(tuple(sorted((a, b, c))))

print([list(x) for x in res])