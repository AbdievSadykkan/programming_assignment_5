a = list(map(int, input().split()))
odds = [x for x in a if x % 2 != 0]
print(min(odds) if odds else 0)
