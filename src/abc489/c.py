N, Q = map(int, input().split())

events = []

for _ in range(N):
    L, R = map(int, input().split())
    events.append((L, 4, _))
    events.append((R, 1, _))

for i in range(Q):
    S, E = map(int, input().split())
    events.append((S, 2, i))
    events.append((E, 3, i))


events.sort(key=lambda x: (x[0], x[1]))
ans = [N for i in range(Q)]

cnt_start = 0
cnt_end = 0

for time, event, id in events:
    if event == 4:
        cnt_start += 1
    elif event == 1:
        cnt_end += 1
    elif event == 2:
        ans[id] += cnt_end
    else:
        ans[id] -= cnt_start

print("\n".join([str(a) for a in ans]))
