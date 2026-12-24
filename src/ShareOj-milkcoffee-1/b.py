import sys

run = int(input())
N = int(input())

if run == 1:
    S = [list(input()) for i in range(N - 1)]
    for i in range(N - 1):
        s = 0
        for j in range(N - 1):
            s += int(S[i][j])
        S[i].append(str(s % 2))
    last = []
    for j in range(N):
        s = 0
        if j == N - 1:
            s += 1
        for i in range(N - 1):
            s += int(S[i][j])
        last.append(str(s % 2))
    S.append(last)
    for i in range(N):
        print("".join(S[i]), flush=True)
else:
    S = [input() for i in range(N)]
    retu_sum = [0 for i in range(N)]
    gyou_sum = [0 for i in range(N)]
    for i in range(N):
        s = 0
        for j in range(N):
            s += int(S[i][j])
        gyou_sum[i] = s
    for j in range(N):
        s = 0
        for i in range(N):
            s += int(S[i][j])
        retu_sum[j] = s

    for A in range(N):
        for B in range(N):
            if retu_sum[B] % 2 == 1 and gyou_sum[A] % 2 == 1:
                ans = [[0 for j in range(N - 1)] for i in range(N - 1)]
                A += 1
                B += 1
                for i in range(N - 1):
                    res = []
                    for j in range(N - 1):
                        res.append(S[(i + A) % N][(j + B) % N])
                    print("".join(res))
