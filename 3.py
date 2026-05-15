favorite = set(input().split())
friends = int(input())

friends_favorite = set()

for _ in range(friends):
    friends_favorite |= set(input().split())

result = favorite - friends_favorite

print(len(result))
