n = int(input())

numbers = set(range(2, n))

for num in range(2, n):
    if num in numbers:
        numbers -= set(range(num * 2, n, num))

print(*sorted(numbers))