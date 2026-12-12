# binary_search

## Summary

- 単調な判定関数 `is_ok(x)` について、`True` になる最大の整数 `x` を探すコピペ用スニペット
- 先に `is_ok(x)` を定義してから使う
- `ok = 0` が `True`、どこかで `False` になることを前提に、`ng` を倍々で広げてから二分探索する

## 小さいほうから K 番目の値を二分探索する

値を昇順に並べたときの K 番目を考える。K は 1 始まりで、同じ値も出現した回数だけ数える。

**K 番目の値が b 以上 ⇔ b 未満の値が K 個未満**

b 未満の値が K 個以上あれば、昇順の先頭 K 個がすべて b 未満になる。b 未満の値が K 個未満なら、K 番目には b 以上の値が来る。b と等しい値は個数に含めない。

候補 b を大きくすると、b 未満の値の個数は減らない。したがって「b 未満の値が K 個未満」という判定は、b を小さいほうから見ると真から偽に切り替わる。整数の値を扱うなら、**判定が真になる最大の b** が K 番目の値になる。個数を効率よく求められる問題では、値をすべて列挙して並べる手間を省ける。

たとえば値が 1, 3, 3, 7 で K = 3 のとき、b = 3 では b 未満の値は 1 個なので真、b = 4 では 3 個なので偽。答えは 3 になる。

初期境界には、最小値以下を真、最大値より大きい値を偽として使える。負の値があり得る場合は、下のスニペットの初期値 `ok = 0` が真か確認する。

## Snippet

```python
ok = 0
ng = 1

while is_ok(ng):
    ok = ng
    **ng** *= 2

while ng - ok > 1:
    mid = (ok + ng) // 2
    if is_ok(mid):
        ok = mid
    else:
        ng = mid

ans = ok
```

- `ans`: `is_ok(x)` が `True` になる最大の `x`
- 計算量: `O(log ans)` 回の判定

## Usage

```python
def is_ok(x):
    return x * x <= 50


ok = 0
ng = 1

while is_ok(ng):
    ok = ng
    ng *= 2

while ng - ok > 1:
    mid = (ok + ng) // 2
    if is_ok(mid):
        ok = mid
    else:
        ng = mid

ans = ok
print(ans)  # 7
```

## References

- [Binary Search - Algorithms for Competitive Programming](https://cp-algorithms.com/num_methods/binary_search.html)
  - 単調述語で境界を探す考え方と、境界不変条件を参考にした
- [bisect - Array bisection algorithm - Python documentation](https://docs.python.org/3/library/bisect.html)
  - 二分探索が挿入点、つまり境界を返す API として使われる点を確認した

## Related

- 問題: [AtCoder Beginner Contest 457 D](https://atcoder.jp/contests/abc457/tasks/abc457_d)
- 自分の解答: [../../src/abc457/d.py](../../src/abc457/d.py)
