---
outline: deep
---

# trim_start
仅去除字符串开头的空白或指定字符。

```python
from usepy import trim_start
```

### 签名

```python
def trim_start(string: str, chars: Optional[str] = None) -> str
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `string` | `str` | 必填 | 要处理的字符串 |
| `chars` | `Optional[str]` | `None` | 要去除的字符集合，`None` 表示空白字符 |

### 返回值

- `str`: 仅去除开头字符后的字符串

### 例子

```python
>>> trim_start('  hello  ')
'hello  '
>>> trim_start('xxhelloxx', 'x')
'helloxx'
```

### 注意事项

- 底层是 `str.lstrip`，`chars` 同样是字符集合。
- 与 [`trim`](/api/string/trim) 的区别：只处理左侧，右侧保持原样。
