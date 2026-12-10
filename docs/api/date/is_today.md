---
outline: deep
---

# is_today
判断给定的日期或时间是否为今天。

```python
from usepy import is_today
```

### 签名

```python
def is_today(dt: Union[datetime, date, str]) -> bool
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `dt` | `Union[datetime, date, str]` | 必填 | 要判断的日期、时间或日期字符串 |

### 返回值

- `bool`: 是今天返回 `True`，否则返回 `False`

### 异常

- `ValueError`: `dt` 是字符串且无法被 [`parse`](/api/date/parse) 解析时抛出

### 例子

```python
>>> from datetime import datetime, date, timedelta
>>> is_today(datetime.now())
True
>>> is_today(date.today())
True
>>> is_today(date.today() - timedelta(days=1))
False
>>> is_today('2023-01-01')
False
```

### 注意事项

- `datetime` 会先取 `.date()` 再比较，因此当天的任意时刻都算今天。
- 字符串会先交给 [`parse`](/api/date/parse) 解析，支持它认识的所有格式。
- 以运行机器的本地日期为准，没有时区参数。
