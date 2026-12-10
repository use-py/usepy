---
outline: deep
---

# to_datetime
将 10 位或 13 位时间戳转换为本地时区的 `datetime` 对象。

```python
from usepy import to_datetime
```

### 签名

```python
def to_datetime(ts: int) -> datetime
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `ts` | `int` | 必填 | 时间戳，按十进制位数判断是秒还是毫秒 |

### 返回值

- `datetime`: 对应的本地时间 `datetime`（naive，不带时区）

### 异常

- `ValueError`: 时间戳位数不是 10 或 13 时抛出
- `TypeError`: `ts` 不是数字（例如传入字符串）时抛出

### 例子

```python
>>> to_datetime(1700000000)  # 10 位，按秒解释
datetime.datetime(2023, 11, 15, 6, 13, 20)
>>> to_datetime(1700000000000)  # 13 位，按毫秒解释
datetime.datetime(2023, 11, 15, 6, 13, 20)
>>> to_datetime(-1)
Traceback (most recent call last):
    ...
ValueError: timestamp digits must be 10 or 13
```

### 注意事项

- 通过 `len(str(ts))` 判断位数，所以负数时间戳会直接报错。
- 使用 `datetime.fromtimestamp`，结果取决于运行机器的本地时区，不返回带 `tzinfo` 的对象。
- 与 [`timestamp`](/api/date/timestamp) 互逆：`to_datetime(timestamp(dt))` 在 10 位精度下可还原到秒。
