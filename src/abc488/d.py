N = int(input())
P = list(map(int, input().split()))

LOGK = 61
doubling = [[0 for i in range(N)] for k in range(LOGK + 1)]

for i in range(N):
    doubling[0][i] = P[i] - 1

for k in range(LOGK):
    for i in range(N):
        doubling[k + 1][i] = doubling[k][doubling[k][i]]

D = 10 * N
cnt = [0 for i in range(N)]
for i in range(N):
    now = i
    for k in range(LOGK):
        if D >> k & 1:
            now = doubling[k][now]
    cnt[now] += 1

# print(cnt)

ans = 0
for i in range(N):
    ans += cnt[i] * (cnt[i] - 1) // 2


print(ans)
