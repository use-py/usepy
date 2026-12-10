---
outline: deep
---

# trim_end
仅去除字符串末尾的空白或指定字符。

```python
from usepy import trim_end
```

### 签名

```python
def trim_end(string: str, chars: Optional[str] = None) -> str
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `string` | `str` | 必填 | 要处理的字符串 |
| `chars` | `Optional[str]` | `None` | 要去除的字符集合，`None` 表示空白字符 |

### 返回值

- `str`: 仅去除末尾字符后的字符串

### 例子

```python
>>> trim_end('  hello  ')
'  hello'
>>> trim_end('xxhelloxx', 'x')
'xxhello'
```

### 注意事项

- 底层是 `str.rstrip`，`chars` 同样是字符集合。
- 与 [`trim_start`](/api/string/trim_start) 配对，两者合起来等价于 [`trim`](/api/string/trim)。
