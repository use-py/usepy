---
outline: deep
---

# drop_right
丢弃序列末尾的 n 个元素，返回剩余部分。

```python
from usepy import drop_right
```

### 签名

```python
def drop_right(arr: Sequence[T], n: int = 1) -> List[T]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `arr` | `Sequence[T]` | 必填 | 源序列 |
| `n` | `int` | `1` | 从末尾丢弃多少个元素 |

### 返回值

- `List[T]`: 去掉末尾 `n` 个元素后的新列表

### 例子

```python
>>> drop_right([1, 2, 3, 4, 5], 2)
[1, 2, 3]
>>> drop_right([1, 2, 3])  # 默认 n=1
[1, 2]
>>> drop_right([1, 2, 3], 0)
[1, 2, 3]
>>> drop_right([1, 2, 3], 10)  # 超过长度时返回空列表
[]
>>> drop_right([1, 2, 3], -1)  # 负数不丢弃任何元素
[1, 2, 3]
```

### 注意事项

- `n <= 0` 时返回原序列的浅拷贝，负数不会触发切片语义。
- 返回新列表，原序列不变。
- 与 [`take_right`](/api/list/take_right) 互补：一个保留末尾，一个丢弃末尾。
