---
outline: deep
---

# pad_start
在字符串左侧填充到指定长度。

```python
from usepy import pad_start
```

### 签名

```python
def pad_start(string: str, length: int, pad: str = ' ') -> str
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `string` | `str` | 必填 | 要填充的字符串 |
| `length` | `int` | 必填 | 目标总长度 |
| `pad` | `str` | `' '` | 填充字符串 |

### 返回值

- `str`: 左侧填充后的字符串

### 例子

```python
>>> pad_start('abc', 5)
'  abc'
>>> pad_start('abc', 6, 'x')
'xxxabc'
>>> pad_start('abc', 2)  # 已达到长度，原样返回
'abc'
>>> pad_start('a', 5, 'ab')  # 多字符填充会被循环截断
'ababa'
>>> pad_start('a', 5, '')  # 空填充串不生效
'a'
```

### 注意事项

- 与 JS 的 `padStart` 行为一致：多字符 `pad` 会循环拼接到刚好填满，不会超长。
- `pad` 为空串时直接返回原字符串，不会抛异常。
- 填充内容无法控制字符宽度，中文填充会按字符数而不是显示宽度计算。
- 与 [`pad_end`](/api/string/pad_end) 相反：一个在左，一个在右。
