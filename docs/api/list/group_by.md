---
outline: deep
---

# group_by
按函数生成的键对序列元素分组。

```python
from usepy import group_by
```

### 签名

```python
def group_by(arr: Sequence[T], key_func: Callable[[T], K]) -> Dict[K, List[T]]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `arr` | `Sequence[T]` | 必填 | 要分组的序列 |
| `key_func` | `Callable[[T], K]` | 必填 | 接收元素、返回分组键的函数 |

### 返回值

- `Dict[K, List[T]]`: 键为分组键、值为该组元素列表的字典；空序列返回 `{}`

### 例子

```python
>>> group_by([1, 2, 3, 4, 5], lambda x: x % 2)
{1: [1, 3, 5], 0: [2, 4]}
>>> group_by(['apple', 'banana', 'apricot'], lambda x: x[0])
{'a': ['apple', 'apricot'], 'b': ['banana']}
>>> group_by(['a', 'bb', 'c', 'dd'], len)
{1: ['a', 'c'], 2: ['bb', 'dd']}
>>> group_by([], lambda x: x)
{}
```

### 注意事项

- 结果字典的键顺序按元素首次出现顺序（Python 3.7+ 字典保序）。
- 分组键必须可哈希，否则会抛 `TypeError`。
- 与 [`count_by`](/api/list/count_by) 的区别：`count_by` 只统计每组的数量，本函数保留元素本身。
