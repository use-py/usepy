---
outline: deep
---

# is_tomorrow
判断给定的日期或时间是否为明天。

```python
from usepy import is_tomorrow
```

### 签名

```python
def is_tomorrow(dt: Union[datetime, date, str]) -> bool
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `dt` | `Union[datetime, date, str]` | 必填 | 要判断的日期、时间或日期字符串 |

### 返回值

- `bool`: 是明天返回 `True`，否则返回 `False`

### 异常

- `ValueError`: `dt` 是字符串且无法被 [`parse`](/api/date/parse) 解析时抛出

### 例子

```python
>>> from datetime import datetime, date, timedelta
>>> is_tomorrow(date.today() + timedelta(days=1))
True
>>> is_tomorrow(date.today())
False
>>> is_tomorrow(datetime.now() + timedelta(days=1))
True
```

### 注意事项

- 判断基准是本地日期 `date.today() + timedelta(days=1)`。
- 三个"日"判断函数（`is_today` / `is_yesterday` / `is_tomorrow`）的参数与行为完全一致，只是基准日期不同。
