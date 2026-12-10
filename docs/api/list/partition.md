---
outline: deep
---

# partition
按条件把序列拆成"满足"和"不满足"两个列表。

```python
from usepy import partition
```

### 签名

```python
def partition(arr: Sequence[T], predicate: Callable[[T], bool]) -> Tuple[List[T], List[T]]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `arr` | `Sequence[T]` | 必填 | 要拆分的序列 |
| `predicate` | `Callable[[T], bool]` | 必填 | 判断条件 |

### 返回值

- `Tuple[List[T], List[T]]`: `(满足条件的元素, 不满足条件的元素)`，两者都保持原相对顺序

### 例子

```python
>>> matches, rest = partition([1, 2, 3, 4, 5], lambda x: x % 2 == 0)
>>> matches
[2, 4]
>>> rest
[1, 3, 5]
>>> partition(['a', 'bb', 'ccc'], lambda x: len(x) > 1)
(['bb', 'ccc'], ['a'])
>>> partition([], lambda x: x > 0)
([], [])
```

### 注意事项

- 一次遍历完成拆分，比两次列表推导更省一次扫描。
- 返回两个**新**列表，原序列不变。
- 与 [`group_by`](/api/list/group_by) 的区别：这里固定分成两组，不生成任意键。
