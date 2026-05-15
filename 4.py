first = set(map(int,input().split()))
second = set(map(int,input().split()))
number = int(input())

common = first & second

if number in common:
    print("Принадлежит")
else:
    print("Нет")