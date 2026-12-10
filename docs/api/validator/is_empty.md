---
outline: deep
---

# is_empty
判断一个值是否为空（`None`、空白字符串、空容器、`0`、`False`）。

```python
from usepy import is_empty
```

### 签名

```python
def is_empty(value: Any) -> bool
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `value` | `Any` | 必填 | 要判断的值 |

### 返回值

- `bool`: 视为空返回 `True`，否则返回 `False`

### 例子

```python
>>> is_empty(None)
True
>>> is_empty('')
True
>>> is_empty('   ')  # 纯空白字符串也算空
True
>>> is_empty([])
True
>>> is_empty(())
True
>>> is_empty({})
True
>>> is_empty(0)
True
>>> is_empty(False)
True
>>> is_empty('hello')
False
>>> is_empty([1])
False
>>> is_empty(True)  # True 不算空
False
```

### 注意事项

- 字符串会先 `strip()` 再判断长度，所以 `'   '` 判为空；`bytes`/`bytearray` 只判断长度，`b'  '` 判为非空。
- `0`、`0.0`、`False` 都判为空，但 `True` 不是。
- 其它类型（例如自定义对象）一律返回 `False`，不会尝试调用 `len()`。
