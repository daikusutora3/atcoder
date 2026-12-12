def comb_small_k(n, k, mod):
    """素数 mod で、min(k, n-k) 回の積から nCk を求める。

    計算量: 時間 O(min(k, n-k) + log mod)、追加空間 O(1)。

    Source: https://github.com/daikusutora3/atcoder
    """
    if mod <= 1:
        raise ValueError("mod must be greater than 1")
    if n < 0 or k < 0 or k > n:
        return 0

    k = min(k, n - k)
    if k >= mod:
        raise ValueError("min(k, n-k) must be smaller than mod")

    num = 1
    den = 1
    for i in range(1, k + 1):
        num = num * (n - k + i) % mod
        den = den * i % mod

    return num * pow(den, mod - 2, mod) % mod


def pascal_row(n, mod):
    """Pascal の漸化式で [nC0, nC1, ..., nCn] mod mod を返す。

    計算量: 時間 O(n^2)、空間 O(n)。

    Source: https://github.com/daikusutora3/atcoder
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if mod <= 0:
        raise ValueError("mod must be positive")

    row = [0] * (n + 1)
    row[0] = 1 % mod

    for i in range(1, n + 1):
        for j in range(i, 0, -1):
            row[j] = (row[j] + row[j - 1]) % mod

    return row


class ModComb:
    """素数 mod で階乗とその逆元を前計算し、組み合わせや順列を求める。

    max_n は前計算する最大添字で、0 <= max_n < mod が必要。
    計算量: 構築時間 O(max_n + log mod)、空間 O(max_n)。各取得・計算は時間 O(1)。

    Source: https://github.com/daikusutora3/atcoder
    """

    def __init__(self, max_n, mod):
        """素数 mod で 0 から max_n までの階乗と階乗の逆元を前計算する。

        計算量: 時間 O(max_n + log mod)、空間 O(max_n)。
        """
        if max_n < 0:
            raise ValueError("max_n must be non-negative")
        if mod <= 1:
            raise ValueError("mod must be greater than 1")
        if max_n >= mod:
            raise ValueError("max_n must be smaller than mod")

        self.max_n = max_n
        self.mod = mod

        fact = [1] * (max_n + 1)
        for i in range(1, max_n + 1):
            fact[i] = fact[i - 1] * i % mod

        inv_fact = [1] * (max_n + 1)
        inv_fact[max_n] = pow(fact[max_n], mod - 2, mod)
        for i in range(max_n, 0, -1):
            inv_fact[i - 1] = inv_fact[i] * i % mod

        self.fact = fact
        self.inv_fact = inv_fact

    def factorial(self, n):
        """n! mod mod を返す。n が 0..max_n の範囲外なら ValueError。

        計算量: 時間・追加空間 O(1)。
        """
        if not 0 <= n <= self.max_n:
            raise ValueError("n must be between 0 and max_n")
        return self.fact[n]

    def inv_factorial(self, n):
        """n! の mod における逆元を返す。n が 0..max_n の範囲外なら ValueError。

        計算量: 時間・追加空間 O(1)。
        """
        if not 0 <= n <= self.max_n:
            raise ValueError("n must be between 0 and max_n")
        return self.inv_fact[n]

    def comb(self, n, k):
        """n 個から k 個を選ぶ組み合わせの数を mod で返す。

        n > max_n なら ValueError。それ以外で n < 0 または k が範囲外なら 0。

        計算量: 時間・追加空間 O(1)。
        """
        if n < 0:
            return 0
        if n > self.max_n:
            raise ValueError("n exceeds max_n")
        if k < 0 or k > n:
            return 0
        return (
            self.fact[n] * self.inv_fact[k] % self.mod * self.inv_fact[n - k] % self.mod
        )

    def comb_with_repetition(self, n, k):
        """n 種類から重複を許して k 個を選ぶ組み合わせの数を mod で返す。

        n または k が負なら 0、k が 0 なら 1、n が 0 なら 0。
        n と k が正なら n + k - 1 <= max_n が必要。超えると ValueError。
        計算量: 時間・追加空間 O(1)。
        """
        if n < 0 or k < 0:
            return 0
        if k == 0:
            return 1
        if n == 0:
            return 0
        return self.comb(n + k - 1, k)

    def perm(self, n, k):
        """n 個から k 個を選んで並べる順列の数を mod で返す。

        n > max_n なら ValueError。それ以外で n < 0 または k が範囲外なら 0。

        計算量: 時間・追加空間 O(1)。
        """
        if n < 0:
            return 0
        if n > self.max_n:
            raise ValueError("n exceeds max_n")
        if k < 0 or k > n:
            return 0
        return self.fact[n] * self.inv_fact[n - k] % self.mod
