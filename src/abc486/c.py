N, K = map(int, input().split())
tentou = [0 for i in range(N)]
S = input()

ans = 0
for i in range(N):
    # print("===", i, "===")
    j = i
    flag = False
    while j < N and S[j] == "o" and tentou[j] == 0:
        flag = True
        tentou[j] = 1
        j += K
    # print(tentou)
    if flag:
        ans += 1

print(ans)
