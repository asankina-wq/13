from itertools import chain, combinations

nums = input().split()

subsets = list(
    chain.from_iterable(
        combinations(nums, r)
        for r in range(len(nums) + 1)
    )
)

for s in subsets:
    print(s)