---
outline: deep
---

# take_right
取序列末尾的 n 个元素，返回新列表。

```python
from usepy import take_right
```

### 签名

```python
def take_right(arr: Sequence[T], n: int = 1) -> List[T]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `arr` | `Sequence[T]` | 必填 | 源序列 |
| `n` | `int` | `1` | 从末尾取多少个元素 |

### 返回值

- `List[T]`: 末尾 `n` 个元素的新列表

### 例子

```python
>>> take_right([1, 2, 3, 4, 5], 2)
[4, 5]
>>> take_right([1, 2, 3])  # 默认 n=1
[3]
>>> take_right([1, 2, 3], 0)
[]
>>> take_right([1, 2, 3], 10)  # 超过长度时返回全部
[1, 2, 3]
>>> take_right([1, 2, 3], -1)  # 负数返回空列表
[]
```

### 注意事项

- 与 [`take`](/api/list/take) 不同，`n <= 0` 时会显式返回 `[]`，负数不会退化成切片语义。
- 返回新列表，原序列不变。
- 与 [`drop_right`](/api/list/drop_right) 互补：一个保留末尾，一个丢弃末尾。
