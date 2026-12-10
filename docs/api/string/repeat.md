---
outline: deep
---

# repeat
将字符串重复 n 次。

```python
from usepy import repeat
```

### 签名

```python
def repeat(string: str, n: int) -> str
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `string` | `str` | 必填 | 要重复的字符串 |
| `n` | `int` | 必填 | 重复次数 |

### 返回值

- `str`: 重复 `n` 次后的字符串

### 例子

```python
>>> repeat('abc', 3)
'abcabcabc'
>>> repeat('x', 0)
''
>>> repeat('', 5)
''
>>> repeat('ab', -1)  # 负数与 0 一样返回空串
''
```

### 注意事项

- 等价于 `string * n`，`n <= 0` 时返回空串。
- 大 `n` 会一次性占用内存，拼接长文本时注意内存增长。
- 与 [`pad_start`](/api/string/pad_start) / [`pad_end`](/api/string/pad_end) 的关系：填充内部就是用重复拼出来的。
