---
outline: deep
---

# to_int
将任意值安全地转换为整数，转换失败时返回默认值。

```python
from usepy import to_int
```

### 签名

```python
def to_int(value: Any, default: Optional[int] = None) -> Optional[int]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `value` | `Any` | 必填 | 要转换的值 |
| `default` | `Optional[int]` | `None` | 转换失败时返回的值 |

### 返回值

- `Optional[int]`: 转换成功时返回整数，失败或 `value` 为 `None` 时返回 `default`

### 异常

本函数不会抛出异常，`ValueError` 和 `TypeError` 都会被捕获并返回 `default`。

### 例子

```python
>>> to_int('123')
123
>>> to_int('-456')
-456
>>> to_int(45.67)  # 浮点数直接截断，不做四舍五入
45
>>> to_int('abc', default=0)
0
>>> to_int('12.5', default=0)  # 小数字符串无法用 int() 解析
0
>>> to_int(None)
None
```

### 注意事项

- `None` 会直接返回 `default`，不会尝试转换。
- 浮点数走 `int()` 截断（`45.67` 得 `45`，`-78.9` 得 `-78`），不是四舍五入。
- `'12.5'` 这类小数字符串会转换失败并返回 `default`，需要小数时请用 [`to_float`](/api/converter/to_float)。
- 布尔值按 Python 语义转换：`to_int(True)` 返回 `1`。
- 与 `to_string` 的差别：本函数失败时静默返回默认值，而不是抛出异常。
