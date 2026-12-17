a = list(map(int, input().split()))
max_count = 0
ans = a[0]
for x in a:
    cnt = a.count(x)
    if cnt > max_count:
        max_count = cnt
        ans = x
print(ans)
