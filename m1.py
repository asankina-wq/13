numbers = list(map(int, input().split()))
x = int(input())

seen = set()
repeat = set()

for num in numbers:
    if num in seen:
        repeat.add(num)
    else:
        seen.add(num)

if x in repeat:
    print("YES")
else:
    print("NO")
