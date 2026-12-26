N = int(input())


# １が連続してるならfalse, 連続していないならTrue
def check(bit):
    global N
    for i in range(N - 1):
        if bit >> i & 1 and bit >> (i + 1) & 1:
            return False

    return True


def dfs(bit, l):
    global N
    if len(l) == 5:
        print("=======")
        for a in l:
            print(format(a, f"0{N}b"))
    ans = l
    for i in range(N):
        nbit = bit ^ (1 << i)
        if nbit not in l and check(nbit):
            res = dfs(nbit, l + [nbit])
            if len(res) > len(ans):
                ans = res
    return ans


ans = []
for bit in range(2**N):
    if not check(bit):
        continue

    res = dfs(bit, [])
    if len(res) > len(ans):
        ans = res


print(len(ans))
for a in ans:
    print(format(a, f"0{N}b"))
