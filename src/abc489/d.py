from atcoder.scc import SCCGraph

N = int(input())
G = SCCGraph(N)
A = list(map(int, input().split()))
for i in range(N):
    G.add_edge(i, A[i] - 1)

scc = G.scc()

ans = 0
for c in scc:
    if len(c) > 1:
        ans += len(c)

print(ans)
