N, M = map(int, input().split())
s = set()

for _ in range(M):
    a, b = map(int, input().split())
    if a < b:
        a, b = b, a
    s.add(a * (N + 1) + b)

print(len(s))
