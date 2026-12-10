---
outline: deep
---

# map_keys
用函数转换字典的每个键，返回新字典。

```python
from usepy import map_keys
```

### 签名

```python
def map_keys(d: Dict[K, V], mapper: Callable[[K], K2]) -> Dict[K2, V]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `d` | `Dict[K, V]` | 必填 | 源字典 |
| `mapper` | `Callable[[K], K2]` | 必填 | 接收旧键、返回新键的函数 |

### 返回值

- `Dict[K2, V]`: 键被转换后的新字典

### 例子

```python
>>> map_keys({'a': 1, 'b': 2}, str.upper)
{'A': 1, 'B': 2}
>>> map_keys({1: 'a', 2: 'b'}, lambda x: x * 2)
{2: 'a', 4: 'b'}
>>> map_keys({}, str.upper)
{}
```

### 注意事项

- 转换后若出现重复键，后面的值会覆盖前面的，**不会报错**。
- 返回新字典，原字典不变。
- 与 [`map_values`](/api/dict/map_values) 配对：一个换键，一个换值。
