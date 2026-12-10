---
outline: deep
---

# to_float
将任意值安全地转换为浮点数，转换失败时返回默认值。

```python
from usepy import to_float
```

### 签名

```python
def to_float(value: Any, default: Optional[float] = None) -> Optional[float]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `value` | `Any` | 必填 | 要转换的值 |
| `default` | `Optional[float]` | `None` | 转换失败时返回的值 |

### 返回值

- `Optional[float]`: 转换成功时返回浮点数，失败或 `value` 为 `None` 时返回 `default`

### 异常

本函数不会抛出异常，`ValueError` 和 `TypeError` 都会被捕获并返回 `default`。

### 例子

```python
>>> to_float('123.45')
123.45
>>> to_float(123)
123.0
>>> to_float('abc', default=0.0)
0.0
>>> to_float(None)
None
>>> to_float(' 1.5 ')  # 字符串两侧的空白会被忽略
1.5
```

### 注意事项

- `None` 会直接返回 `default`。
- 底层使用 `float()`，因此 `'inf'`、`'nan'`、`'1e3'` 这类写法都能解析，且不会报错。
- 与 [`to_int`](/api/converter/to_int) 互补：需要保留小数时用本函数，需要整数时用 `to_int`。
- 转换失败静默返回 `default`，不抛异常。
