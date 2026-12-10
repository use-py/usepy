---
outline: deep
---

# is_yesterday
判断给定的日期或时间是否为昨天。

```python
from usepy import is_yesterday
```

### 签名

```python
def is_yesterday(dt: Union[datetime, date, str]) -> bool
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `dt` | `Union[datetime, date, str]` | 必填 | 要判断的日期、时间或日期字符串 |

### 返回值

- `bool`: 是昨天返回 `True`，否则返回 `False`

### 异常

- `ValueError`: `dt` 是字符串且无法被 [`parse`](/api/date/parse) 解析时抛出

### 例子

```python
>>> from datetime import datetime, date, timedelta
>>> is_yesterday(date.today() - timedelta(days=1))
True
>>> is_yesterday(date.today())
False
>>> is_yesterday(datetime.now() - timedelta(days=1))
True
```

### 注意事项

- 与 [`is_today`](/api/date/is_today) 同理，`datetime` 只比较日期部分。
- 判断基准是本地日期 `date.today() - timedelta(days=1)`。
