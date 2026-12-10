---
outline: deep
---

# find
返回序列中第一个满足条件的元素。

```python
from usepy import find
```

### 签名

```python
def find(arr: Sequence[T], predicate: Callable[[T], bool], default: Optional[T] = None) -> Optional[T]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `arr` | `Sequence[T]` | 必填 | 要搜索的序列 |
| `predicate` | `Callable[[T], bool]` | 必填 | 判断条件，返回 `True` 表示命中 |
| `default` | `Optional[T]` | `None` | 未找到时返回的值 |

### 返回值

- `Optional[T]`: 第一个满足条件的元素；没有命中时返回 `default`

### 例子

```python
>>> find([1, 2, 3, 4], lambda x: x > 2)
3
>>> find([1, 2, 3], lambda x: x > 10)
None
>>> find([1, 2, 3], lambda x: x > 10, default=0)
0
>>> find([], lambda x: x > 0)
None
>>> find([0, 1], lambda x: x == 0)  # 元素本身是 0 时能正确命中
0
```

### 注意事项

- 只返回第一个命中项，需要全部命中项时请用列表推导或 [`partition`](/api/list/partition)。
- 判断是否命中用的是 `predicate` 的返回值真值性，不强制是 `bool`。
- 与内置 `list.index` 的区别：本函数按条件查找并支持默认值，找不到不抛异常。
