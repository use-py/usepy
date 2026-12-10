---
outline: deep
---

# find_index
返回序列中第一个满足条件的元素下标。

```python
from usepy import find_index
```

### 签名

```python
def find_index(arr: Sequence[T], predicate: Callable[[T], bool]) -> int
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `arr` | `Sequence[T]` | 必填 | 要搜索的序列 |
| `predicate` | `Callable[[T], bool]` | 必填 | 判断条件 |

### 返回值

- `int`: 第一个命中元素的下标；没有命中时返回 `-1`

### 例子

```python
>>> find_index([1, 2, 3, 4], lambda x: x > 2)
2
>>> find_index([1, 2, 3], lambda x: x > 10)
-1
>>> find_index([], lambda x: x > 0)
-1
>>> find_index([1, 2, 3, 2, 1], lambda x: x == 2)
1
```

### 注意事项

- 未命中返回 `-1` 而不是抛 `ValueError`，调用方需要自行判断。
- 下标从 `0` 开始。
- 与 [`find`](/api/list/find) 配对：一个拿元素，一个拿下标。
