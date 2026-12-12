S = input()

A = set()
for s in S:
    A.add(s)

print("".join(list(A)))
# ​print(*set(S), sep="")
