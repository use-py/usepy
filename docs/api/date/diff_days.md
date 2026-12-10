---
outline: deep
---

# diff_days
计算两个日期之间相差的整天数。

```python
from usepy import diff_days
```

### 签名

```python
def diff_days(dt1: Union[datetime, date, str], dt2: Union[datetime, date, str]) -> int
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `dt1` | `Union[datetime, date, str]` | 必填 | 被减数 |
| `dt2` | `Union[datetime, date, str]` | 必填 | 减数 |

### 返回值

- `int`: `dt1 - dt2` 的天数，`dt1` 更早时为负数

### 异常

- `ValueError`: 任一参数是字符串且无法被 [`parse`](/api/date/parse) 解析时抛出

### 例子

```python
>>> from datetime import datetime, date
>>> diff_days('2023-01-10', '2023-01-05')
5
>>> diff_days(date(2023, 1, 1), date(2023, 1, 5))
-4
>>> diff_days(datetime(2023, 1, 10, 23, 0), datetime(2023, 1, 5, 1, 0))  # 只比日期部分
5
```

### 注意事项

- `datetime` 会先取 `.date()`，因此同一天的不同时刻相差 `0` 天，不做小时级别的舍入。
- 返回整数天数，不包含小数。
- 与 [`add_days`](/api/date/add_days) 互逆：`add_days(dt2, diff_days(dt1, dt2))` 在日期层面回到 `dt1`。
