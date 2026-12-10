---
outline: deep
---

# is_number
判断一个值是否为数字（整数、浮点数或数字字符串）。

```python
from usepy import is_number
```

### 签名

```python
def is_number(value: Any) -> bool
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `value` | `Any` | 必填 | 要检查的值 |

### 返回值

- `bool`: 是数字或数字字符串返回 `True`，否则返回 `False`

### 例子

```python
>>> is_number(123)
True
>>> is_number(-78.9)
True
>>> is_number('123.45')
True
>>> is_number('-123')
True
>>> is_number(' 12 ')  # 两侧空白会被忽略
True
>>> is_number('abc')
False
>>> is_number('12a34')
False
>>> is_number('')
False
>>> is_number('   ')
False
>>> is_number(None)
False
>>> is_number(True)  # bool 是 int 的子类，返回 True
True
```

### 注意事项

- `bool` 在 Python 中是 `int` 的子类，因此 `is_number(True)` 返回 `True`；如果不希望把布尔当数字，需要额外判断 `isinstance(value, bool)`。
- 数字字符串内部用 `float()` 校验，因此 `'inf'`、`'nan'`、`'1e3'` 也返回 `True`。
- 空字符串和纯空白字符串返回 `False`。
