---
outline: deep
---

# get
按路径安全读取嵌套字典中的值，路径可以是点号字符串或键列表。

```python
from usepy import get
```

### 签名

```python
def get(d: Dict[K, Any], path: Union[str, List[K]], default: Optional[V] = None) -> Optional[V]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `d` | `Dict[K, Any]` | 必填 | 源字典 |
| `path` | `Union[str, List[K]]` | 必填 | 点号分隔的字符串路径，或键列表 |
| `default` | `Optional[V]` | `None` | 路径不存在时返回的值 |

### 返回值

- `Optional[V]`: 路径对应的值；任一层不存在或不是字典时返回 `default`

### 例子

```python
>>> get({'a': {'b': {'c': 1}}}, 'a.b.c')
1
>>> get({'a': {'b': {'c': 1}}}, ['a', 'b', 'c'])
1
>>> get({'a': {'b': 1}}, 'a.x.y')
None
>>> get({'a': {'b': 1}}, 'a.x.y', default=0)
0
>>> get({'a': 1}, '')  # 空字符串会按 ['']
None
```

### 注意事项

- 字符串路径按 `.` 切分，因此**键名本身不能包含点号**；需要这种键时请传列表路径。
- 列表路径保留原始键类型，`get({1: {2: 'x'}}, [1, 2])` 可以取到 `'x'`，而 `'1.2'` 会因键是字符串 `'1'` 而返回 `None`。
- 中途遇到非字典值（例如列表）会直接返回 `default`，不会索引列表。
- 与内置 `dict.get` 的区别：内置只查一层，本函数支持深层路径且不会因中间层缺失而报错。
