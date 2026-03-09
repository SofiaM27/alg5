import sys

n, k = map(int, sys.stdin.readline().split())
ropes = [int(sys.stdin.readline()) for _ in range(n)]

left = 1
right = max(ropes)
ans = 0

while left <= right:
    mid = (left + right) // 2

    pieces = 0
    for r in ropes:
        pieces += r // mid

    if pieces >= k:
        ans = mid
        left = mid + 1
    else:
        right = mid - 1

print(ans)