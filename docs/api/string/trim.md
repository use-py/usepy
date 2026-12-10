---
outline: deep
---

# trim
去除字符串两端的空白或指定字符。

```python
from usepy import trim
```

### 签名

```python
def trim(string: str, chars: Optional[str] = None) -> str
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `string` | `str` | 必填 | 要处理的字符串 |
| `chars` | `Optional[str]` | `None` | 要去除的字符集合，`None` 表示空白字符 |

### 返回值

- `str`: 去除两端字符后的字符串

### 例子

```python
>>> trim('  hello  ')
'hello'
>>> trim('xxhelloxx', 'x')
'hello'
>>> trim('\n\thello\n')
'hello'
>>> trim('xyhelloyx', 'xy')  # chars 是字符集合，不是子串
'hello'
```

### 注意事项

- `chars` 的语义与 `str.strip` 一致：传入的是**字符集合**，任意组合都会被去掉，不是按完整子串匹配。
- 不传 `chars` 时会去掉所有空白字符，包括 `\n`、`\t`。
- 与 `trim_start` / `trim_end` 的关系：本函数等价于两者叠加。
