a = list(map(int, input().split()))
k = int(input())
n = len(a)

def reverse(arr, start, end):
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1

if n > 0:
    k = k % n
    if k > 0:
        reverse(a, 0, n - 1)
        reverse(a, 0, k - 1)
        reverse(a, k, n - 1)

print(*a)
