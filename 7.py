from itertools import permutations

nums = input().split()

for p in sorted(permutations(nums)):
    print(*p)

