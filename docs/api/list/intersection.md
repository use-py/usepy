---
outline: deep
---

# intersection
求多个序列的交集，结果顺序由第一个序列决定。

```python
from usepy import intersection
```

### 签名

```python
def intersection(*arrays: Iterable[T]) -> List[T]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `*arrays` | `Iterable[T]` | 可变参数 | 要求交集的序列，至少一个 |

### 返回值

- `List[T]`: 同时出现在所有序列中的元素；无参数或无交集时返回 `[]`

### 例子

```python
>>> intersection([1, 2, 3], [2, 3, 4], [2, 3, 5])
[2, 3]
>>> intersection([1, 2, 3], [4, 5, 6])
[]
>>> intersection([1, 2, 2, 3], [2, 3])  # 结果去重
[2, 3]
>>> intersection([1, 2, 2])  # 只有一个序列时同样去重
[1, 2]
>>> intersection()
[]
```

### 注意事项

- 结果去重，且顺序遵循第一个序列中首次出现的顺序。
- 元素必须可哈希（内部转成 `set` 查找），列表等不可哈希元素会抛 `TypeError`。
- 与 [`difference`](/api/list/difference) 互补：一个求交，一个求差。
