---
outline: deep
---

# map_values
用函数转换字典的每个值，返回新字典。

```python
from usepy import map_values
```

### 签名

```python
def map_values(d: Dict[K, V], mapper: Callable[[V], V2]) -> Dict[K, V2]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `d` | `Dict[K, V]` | 必填 | 源字典 |
| `mapper` | `Callable[[V], V2]` | 必填 | 接收旧值、返回新值的函数 |

### 返回值

- `Dict[K, V2]`: 值被转换后的新字典，键保持不变

### 例子

```python
>>> map_values({'a': 1, 'b': 2}, lambda x: x * 2)
{'a': 2, 'b': 4}
>>> map_values({'a': 'x', 'b': 'y'}, str.upper)
{'a': 'X', 'b': 'Y'}
>>> map_values({}, lambda x: x)
{}
```

### 注意事项

- 只转换最外层的值，嵌套字典不会被递归处理。
- 返回新字典，原字典不变。
- 与 [`map_keys`](/api/dict/map_keys) 配对使用。
