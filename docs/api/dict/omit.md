---
outline: deep
---

# omit
从字典中排除指定的键，返回新字典。

```python
from usepy import omit
```

### 签名

```python
def omit(d: Dict[K, V], keys: Iterable[K]) -> Dict[K, V]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `d` | `Dict[K, V]` | 必填 | 源字典 |
| `keys` | `Iterable[K]` | 必填 | 要排除的键 |

### 返回值

- `Dict[K, V]`: 去掉指定键后的新字典

### 例子

```python
>>> omit({'a': 1, 'b': 2, 'c': 3}, ['b'])
{'a': 1, 'c': 3}
>>> omit({'a': 1, 'b': 2}, ['x', 'y'])  # 不存在的键无影响
{'a': 1, 'b': 2}
>>> omit({'a': 1, 'b': 2}, ['a', 'b'])
{}
>>> omit({}, ['a'])
{}
```

### 注意事项

- 先把 `keys` 转成 `set`，因此 `keys` 可以是任意可迭代对象（生成器也可以），且排除操作是 O(1) 查找。
- 返回新字典，原字典不变；值为浅拷贝。
- 与 [`pick`](/api/dict/pick) 互为反向操作。
