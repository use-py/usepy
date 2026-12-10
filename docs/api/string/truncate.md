---
outline: deep
---

# truncate
把字符串截断到指定长度，并以省略符结尾。

```python
from usepy import truncate
```

### 签名

```python
def truncate(string: str, length: int = 30, omission: str = '...') -> str
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `string` | `str` | 必填 | 要截断的字符串 |
| `length` | `int` | `30` | 结果的最大长度（含省略符） |
| `omission` | `str` | `'...'` | 截断后追加的省略符 |

### 返回值

- `str`: 截断后的字符串；原长度不超过 `length` 时原样返回

### 例子

```python
>>> truncate('hello world this is a long string', 15)
'hello world ...'
>>> truncate('short', 10)
'short'
>>> truncate('hello world', 8, omission='~')
'hello w~'
>>> truncate('hello', 5)  # 恰好等于长度，不截断
'hello'
>>> truncate('hello', 2)  # 省略符本身比 length 还长时只保留省略符前缀
'..'
```

### 注意事项

- `length` 是**最终结果**长度，不是保留的原文长度：保留部分是 `length - len(omission)`。
- 当 `length - len(omission) <= 0` 时直接返回 `omission[:length]`，结果可能只剩省略符的一部分。
- 按字符（码点）计数，不是按显示宽度，中文与 emoji 都算 1 个字符。
