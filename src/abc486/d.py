N = int(input())

INF = float("inf")
# dp[i番目までのモンスター][今までにj倒している] =消費体力の合計の最小値
dp = [[INF for j in range(N + 1)] for i in range(N + 1)]
dp[0][0] = 0

ans = INF
for i in range(N):
    L, P = map(int, input().split())
    for j in range(N + 1):
        # 何もしないとき
        dp[i + 1][j] = min(dp[i + 1][j], dp[i][j])
        # i番目のモンスターを倒すとき
        if j >= L and j - 1 >= 0:
            dp[i + 1][j] = min(dp[i + 1][j], dp[i][j - 1] + P)
            if i == N - 1:
                ans = min(ans, dp[i][j - 1] + P)

print(-1 if ans == INF else ans)
