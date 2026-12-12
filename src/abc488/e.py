from sortedcontainers import SortedList

N, K = map(int, input().split())

A = list(map(int, input().split()))


def is_ok(b):
    # 平均値がb未満の個数がK未満かどうか
    global N, K, A
    # print("====", b, "====from sortedcontainers import SortedList

N, K = map(int, input().split())

A = list(map(int, input().split()))


def is_ok(b):
    # 平均値がb未満の個数がK未満かどうか
    global N, K, A
    # print("====", b, "====")
    res = []
    for a in A:
        res.append(a - b)
    rui = [0 for i in range(N + 1)]
    for i in range(N):
        rui[i + 1] += rui[i] + res[i]
    sl = SortedList([0])
    cnt = 0
    for r in range(N):
        cnt += r + 1 - sl.bisect_right(rui[r + 1])
        sl.add(rui[r + 1])
    # print("CNT", cnt)
    # print(cnt < K)
    return cnt < K


ok, ng = 0, 10 + 1

while abs(ng - ok) > 1:
    mid = (ok + ng) // 2
    if is_ok(mid):
        ok = mid
    else:
        ng = mid

print(int(ok))
")
    res = []
    for a in A:
        res.append(a - b)
    rui = [0 for i in range(N + 1)]
    for i in range(N):
        rui[i + 1] += rui[i] + res[i]
    sl = SortedList([0])
    cnt = 0
    for r in range(N):
        cnt += r + 1 - sl.bisect_right(rui[r + 1])
        sl.add(rui[r + 1])
    # print("CNT", cnt)
    # print(cnt < K)
    return cnt < K


ok, ng = 0, 10 + 1

while abs(ng - ok) > 1:
    mid = (ok + ng) // 2
    if is_ok(mid):
        ok = mid
    else:
        ng = mid

print(int(ok))
