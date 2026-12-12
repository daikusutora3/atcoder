S = input()
T = input()
U = input()

ans = False
for i in range(2):
    for j in range(2):
        if S[i] + T[j] == U:
            ans = True

if ans:
    print("Yes")
else:
    print("No")
