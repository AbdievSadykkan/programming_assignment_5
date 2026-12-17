a = list(map(int, input().split()))
x = int(input())
pos = 1
for h in a:
    if h >= x:
        pos += 1
    else:
        break
print(pos)
