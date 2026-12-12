from operator import index


class RandomAccessDeque:
    """整数添字で読み書きできる、リングバッファによる両端キュー。

    計算量: 構築 O(n + 1)、空間 O(M + 1)。n は初期要素数、M はこれまでの最大要素数。
    両端への追加は容量を倍増するためならし O(1)。削除・添字アクセス・len は O(1)。
    反復全体は O(k + 1)。k は現在の要素数。

    Source: https://github.com/daikusutora3/atcoder
    """

    def __init__(self, iterable=()):
        """初期要素数 n に対し、時間・空間 O(n + 1) で構築する。"""
        self._buffer = list(iterable)
        self._size = len(self._buffer)
        if not self._buffer:
            self._buffer = [None]
        self._head = 0

    def __len__(self):
        """現在の要素数を O(1) で返す。"""
        return self._size

    def __iter__(self):
        """先頭から反復する。要素数 k に対し時間 O(k + 1)、追加空間 O(1)。"""
        capacity = len(self._buffer)
        for i in range(self._size):
            yield self._buffer[(self._head + i) % capacity]

    def _position(self, i):
        """負の添字も含め、論理添字 i を物理位置に O(1) で変換する。"""
        i = index(i)
        if i < 0:
            i += self._size
        if not 0 <= i < self._size:
            raise IndexError("deque index out of range")
        return (self._head + i) % len(self._buffer)

    def __getitem__(self, i):
        """添字 i の要素を O(1) で返す。"""
        return self._buffer[self._position(i)]

    def __setitem__(self, i, value):
        """添字 i の要素を O(1) で置き換える。"""
        self._buffer[self._position(i)] = value

    def _grow(self):
        """満杯の容量 c を倍増する。時間・追加空間 O(c)。"""
        capacity = len(self._buffer)
        buffer = [None] * (2 * capacity)
        for i, value in enumerate(self):
            buffer[i] = value
        self._buffer = buffer
        self._head = 0

    def append(self, value):
        """末尾に追加する。容量の倍増を含め、ならし O(1)。"""
        if self._size == len(self._buffer):
            self._grow()
        tail = (self._head + self._size) % len(self._buffer)
        self._buffer[tail] = value
        self._size += 1

    def appendleft(self, value):
        """先頭に追加する。容量の倍増を含め、ならし O(1)。"""
        if self._size == len(self._buffer):
            self._grow()
        self._head = (self._head - 1) % len(self._buffer)
        self._buffer[self._head] = value
        self._size += 1

    def pop(self):
        """末尾の要素を取り除いて O(1) で返す。空なら IndexError。"""
        if not self._size:
            raise IndexError("pop from an empty deque")
        tail = (self._head + self._size - 1) % len(self._buffer)
        value = self._buffer[tail]
        self._buffer[tail] = None
        self._size -= 1
        return value

    def popleft(self):
        """先頭の要素を取り除いて O(1) で返す。空なら IndexError。"""
        if not self._size:
            raise IndexError("pop from an empty deque")
        value = self._buffer[self._head]
        self._buffer[self._head] = None
        self._head = (self._head + 1) % len(self._buffer)
        self._size -= 1
        return value
