def solve(L):
    if L == 2:
        graph = [[(1, 0), (1, 1)], []]
        return graph
    for i in range(20, 0, -1):
        if pow(3, i) <= L:
            N = i + 1
            graph = [[] for i in range(N)]
            L -= pow(3, i)
            now = pow(3, i)
            for v in range(N - 1):
                graph[v].append((v + 1, 0))
                graph[v].append((v + 1, pow(3, v)))
                graph[v].append((v + 1, 2 * pow(3, v)))
            j = i - 1
            while j >= 0:
                while pow(3, j) <= L:
                    L -= pow(3, j)
                    graph[j].append((N - 1, now))
                    now += pow(3, j)
                j -= 1
    return graph


L = int(input())
graph = solve(L)
N = len(graph)
M = sum([len(graph[i]) for i in range(len(graph))])
print(N, M)
for i in range(N):
    for v, w in graph[i]:
        print(i + 1, v + 1, w)
