N, M = map(int, input().split())
A = list(map(int, input().split()))
A = set(A)

for i in range(M):
    X, Y = map(int, input().split())
    A.remove(X)
    A.add(Y)

A = sorted(A)

print(*A)
