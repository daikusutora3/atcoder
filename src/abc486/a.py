N = int(input())
S = input()

ans = []

for s in S:
    if s == "A":
        ans.append("Alpha")
    elif s == "B":
        ans.append("Bravo")
    else:
        ans.append("Charlie")

print(*ans)
