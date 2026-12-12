# random_access_deque

## Summary

`RandomAccessDeque` は両端で追加・削除ができ、任意の位置を整数添字で `O(1)` で読み書きできる。
リングバッファが満杯になると容量を倍にする。削除時は容量を維持するため、使用メモリはこれまでの最大要素数を `M` として `O(M + 1)`。

## Functions

| 操作 | 内容 | 時間計算量 |
| --- | --- | --- |
| `RandomAccessDeque(iterable=())` | 初期要素を順に格納する | `O(n + 1)` |
| `append(x)` / `appendleft(x)` | 末尾 / 先頭に追加する | ならし `O(1)` |
| `pop()` / `popleft()` | 末尾 / 先頭の要素を削除して返す | `O(1)` |
| `dq[i]` / `dq[i] = x` | 添字 `i` の要素を取得 / 更新する | `O(1)` |
| `len(dq)` | 現在の要素数を返す | `O(1)` |
| `for x in dq` | 先頭から末尾まで走査する | 全体で `O(k + 1)` |

`n` は初期要素数、`k` は現在の要素数。添字は 0 始まりで、`-1` は末尾を指す。範囲外の添字や空の deque からの削除は `IndexError`。走査中に要素を追加・削除する場合の動作は未定義。

## Usage

```python
from library.data_structure.random_access_deque import RandomAccessDeque

dq = RandomAccessDeque([2, 3])
dq.appendleft(1)
dq.append(4)
print(dq[1], dq[-1])  # 2 4
dq[1] = 20
print(dq.popleft(), dq.pop())  # 1 4
print(list(dq))  # [20, 3]
```

## References

- 典型 90 問 061 の問題文で、両端への追加と任意位置の取得に必要な操作を確認した。[061 - Deck（★2）](https://atcoder.jp/contests/typical90/tasks/typical90_bi)

## Related

- [競プロ典型 90 問 061 - Deck（★2）](https://atcoder.jp/contests/typical90/tasks/typical90_bi)
- [既存の解答](../../src/競プロ典型90問/061.py)
