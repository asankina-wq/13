n = int(input())
common = set()

for _ in range(n):
    courses = set(input().split())
    if not common:
        common = courses
    else:
        common &= courses

print(len(common))