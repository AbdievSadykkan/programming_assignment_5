n, k = map(int, input().split())
pins = ['I'] * n
for _ in range(k):
    l, r = map(int, input().split())
    for j in range(l - 1, r):
        pins[j] = '.'
print(''.join(pins))
