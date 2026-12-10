---
outline: deep
---

# add_days
在日期或时间上增加（或减少）天数。

```python
from usepy import add_days
```

### 签名

```python
def add_days(dt: Union[datetime, date, str], days: int) -> Union[datetime, date]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `dt` | `Union[datetime, date, str]` | 必填 | 原始日期或时间 |
| `days` | `int` | 必填 | 要增加的天数，负数表示减少 |

### 返回值

- `Union[datetime, date]`: 新的日期/时间对象，类型与解析后的 `dt` 一致

### 异常

- `ValueError`: `dt` 是字符串且无法被 [`parse`](/api/date/parse) 解析时抛出

### 例子

```python
>>> from datetime import datetime, date
>>> add_days(date(2023, 1, 1), 5)
datetime.date(2023, 1, 6)
>>> add_days(date(2023, 1, 10), -5)
datetime.date(2023, 1, 5)
>>> add_days(datetime(2023, 1, 1, 12, 0), -3)  # 时分秒保持不变
datetime.datetime(2022, 12, 29, 12, 0)
>>> add_days('2023-01-01', 5)  # 字符串会先被 parse 成 datetime
datetime.datetime(2023, 1, 6, 0, 0)
```

### 注意事项

- 字符串输入经 [`parse`](/api/date/parse) 处理后会变成 `datetime`，因此返回类型也是 `datetime`，不是 `date`。
- 基于 `timedelta`，会自动处理跨月、跨年与闰年。
- 与 [`add_months`](/api/date/add_months) 的区别：本函数按固定天数偏移，不关心"月"的概念。
