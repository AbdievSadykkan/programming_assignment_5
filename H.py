a = list(map(int, input().split()))
min_pos = 1001
for x in a:
    if 0 < x < min_pos:
        min_pos = x
print(min_pos)
