---
outline: deep
---

# pad_end
在字符串右侧填充到指定长度。

```python
from usepy import pad_end
```

### 签名

```python
def pad_end(string: str, length: int, pad: str = ' ') -> str
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `string` | `str` | 必填 | 要填充的字符串 |
| `length` | `int` | 必填 | 目标总长度 |
| `pad` | `str` | `' '` | 填充字符串 |

### 返回值

- `str`: 右侧填充后的字符串

### 例子

```python
>>> pad_end('abc', 5)
'abc  '
>>> pad_end('abc', 6, 'x')
'abcxxx'
>>> pad_end('abc', 2)  # 已达到长度，原样返回
'abc'
>>> pad_end('a', 5, 'ab')
'aabab'
>>> pad_end('a', 5, '')  # 空填充串不生效
'a'
```

### 注意事项

- 多字符 `pad` 会循环拼接到刚好填满，与 JS 的 `padEnd` 一致。
- `pad` 为空串时返回原字符串。
- 与 [`pad_start`](/api/string/pad_start) 相反。
