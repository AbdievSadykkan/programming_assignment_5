queens = [tuple(map(int, input().split())) for _ in range(8)]
beats = False
for i in range(8):
    for j in range(i + 1, 8):
        x1, y1 = queens[i]
        x2, y2 = queens[j]
        if x1 == x2 or y1 == y2 or abs(x1 - x2) == abs(y1 - y2):
            beats = True
            break
    if beats:
        break
print('YES' if beats else 'NO')
