---
outline: deep
---

# nth
获取序列指定下标的元素，越界时返回默认值。

```python
from usepy import nth
```

### 签名

```python
def nth(arr: Sequence[T], n: int, default: Optional[T] = None) -> Optional[T]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `arr` | `Sequence[T]` | 必填 | 源序列 |
| `n` | `int` | 必填 | 下标，负数表示从末尾计数 |
| `default` | `Optional[T]` | `None` | 越界时返回的值 |

### 返回值

- `Optional[T]`: 下标 `n` 处的元素；越界或空序列时返回 `default`

### 例子

```python
>>> nth([1, 2, 3, 4, 5], 1)
2
>>> nth([1, 2, 3, 4, 5], -1)
5
>>> nth([1, 2, 3], 10)
None
>>> nth([1, 2, 3], 10, default=0)
0
>>> nth([], 0)
None
```

### 注意事项

- 支持 Python 的负下标语义（`-1` 是最后一个）。
- 只有 `IndexError` 会被吞掉并返回 `default`；传入非整数下标仍会抛 `TypeError`。
- 与 [`first`](/api/list/first) / [`last`](/api/list/last) 的关系：`nth(arr, 0)` 等价于 `first(arr)`，`nth(arr, -1)` 等价于 `last(arr)`，但 `nth` 支持自定义默认值。
