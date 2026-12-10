---
outline: deep
---

# pick
从字典中挑选指定的键，返回新字典。

```python
from usepy import pick
```

### 签名

```python
def pick(d: Dict[K, V], keys: Iterable[K]) -> Dict[K, V]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `d` | `Dict[K, V]` | 必填 | 源字典 |
| `keys` | `Iterable[K]` | 必填 | 要保留的键 |

### 返回值

- `Dict[K, V]`: 只包含 `d` 中真实存在且被请求的键的新字典

### 例子

```python
>>> pick({'a': 1, 'b': 2, 'c': 3}, ['a', 'c'])
{'a': 1, 'c': 3}
>>> pick({'a': 1, 'b': 2}, ['x', 'y'])  # 不存在的键被忽略
{}
>>> pick({'a': 1, 'b': 2}, ['a', 'x'])
{'a': 1}
>>> pick({}, ['a'])
{}
```

### 注意事项

- 不存在的键会被静默跳过，不会抛 `KeyError`。
- 返回的是新字典，修改结果不影响原字典；但值是浅拷贝，嵌套对象仍共享引用。
- 与 [`omit`](/api/dict/omit) 互为反向操作。
