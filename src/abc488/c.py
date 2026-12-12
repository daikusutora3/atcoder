N = int(input())
S = input()
rui = [0 for i in range(N + 1)]
for i in range(N):
    rui[i + 1] += rui[i] + int(S[i])

ans = float("inf")
cnt1 = S.count("1")
for l in range(N - cnt1 + 1):
    ans = min(ans, cnt1 - (rui[l + cnt1] - rui[l]))

print(ans)
