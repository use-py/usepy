---
outline: deep
---

# add_months
在日期或时间上增加（或减少）月份，月末日期会自动收敛。

```python
from usepy import add_months
```

### 签名

```python
def add_months(dt: Union[datetime, date, str], months: int) -> Union[datetime, date]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `dt` | `Union[datetime, date, str]` | 必填 | 原始日期或时间 |
| `months` | `int` | 必填 | 要增加的月数，负数表示减少 |

### 返回值

- `Union[datetime, date]`: 新的日期/时间对象；输入为 `datetime` 时保留时分秒和微秒

### 异常

- `ValueError`: `dt` 是字符串且无法被 [`parse`](/api/date/parse) 解析时抛出

### 例子

```python
>>> from datetime import datetime, date
>>> add_months(date(2023, 1, 15), 2)
datetime.date(2023, 3, 15)
>>> add_months(date(2023, 11, 15), 3)  # 跨年
datetime.date(2024, 2, 15)
>>> add_months(date(2023, 1, 31), 1)  # 1 月 31 日 -> 2 月 28 日
datetime.date(2023, 2, 28)
>>> add_months(date(2024, 1, 31), 1)  # 闰年 -> 2 月 29 日
datetime.date(2024, 2, 29)
>>> add_months(datetime(2023, 1, 31, 10, 30), 1)
datetime.datetime(2023, 2, 28, 10, 30)
```

### 注意事项

- 目标月份没有对应日期时，会取该月最后一天（例如 1 月 31 日 + 1 个月 = 2 月 28/29 日），不会报错。
- 闰年判断内联实现（能被 4 整除且不能被 100 整除，或能被 400 整除）。
- 输入为 `datetime` 时返回 `datetime` 并保留时间部分；输入为 `date` 时返回 `date`。
