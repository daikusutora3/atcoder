from collections import defaultdict, deque

INF = float("inf")


def solve():
    N, M = map(int, input().split())
    graph = [[] for i in range(N)]
    order = set()
    c2s = defaultdict(set)
    for _ in range(M):
        U, V, C = map(int, input().split())
        U, V = U - 1, V - 1
        graph[U].append((C, V))
        graph[V].append((C, U))
        order.add(C)
        c2s[C].add(U)
        c2s[C].add(V)
    for i in range(N):
        graph[i].sort()
        graph[i] = deque(graph[i])
    order = sorted(order)
    ans = 0
    # dist[v] = [今, 遅延]
    dist = [[0, 0] for i in range(N)]
    for cost in order:
        for v in c2s[cost]:
            while len(graph[v]) and graph[v][0][0] < cost:
                graph[v].popleft()
            while len(graph[v]) and graph[v][0][0] == cost:
                _ncost, nv = graph[v].popleft()
                dist[nv][1] = max(dist[nv][1], cost + dist[v][0])
                ans = max(ans, dist[nv][1])
        for v in c2s[cost]:
            dist[v][0] = max(dist[v][0], dist[v][1])
            dist[v][1] = 0
    print(ans)


T = int(input())
for _ in range(T):
    solve()
