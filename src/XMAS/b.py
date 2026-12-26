from collections import deque

N = int(input())


def Fib(n):
    if n == 1:
        return [deque(["1"]), deque(["0"])]
    elif n == 2:
        return [deque(["0", "1"]), deque(["0", "0"]), deque(["1", "0"])]
    else:
        d1 = Fib(n - 1)
        d2 = Fib(n - 2)
        for i in range(len(d1)):
            d1[i].appendleft("0")
        for i in range(len(d2)):
            d2[i].appendleft("0")
            d2[i].appendleft("1")
        d2.reverse()
        if n % 2 == 1:
            return d2 + d1
        else:
            return d1 + d2


ans = Fib(N)
print(len(ans))

for a in ans:
    print("".join(a))
