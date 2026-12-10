---
outline: deep
---

# starts_with
判断字符串是否以指定前缀开头。

```python
from usepy import starts_with
```

### 签名

```python
def starts_with(string: str, prefix: str) -> bool
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `string` | `str` | 必填 | 要检查的字符串 |
| `prefix` | `str` | 必填 | 前缀 |

### 返回值

- `bool`: 以 `prefix` 开头返回 `True`，否则返回 `False`

### 例子

```python
>>> starts_with('hello world', 'hello')
True
>>> starts_with('hello world', 'world')
False
>>> starts_with('hello', '')
True
>>> starts_with('abc', ('a', 'b'))  # 与 str.startswith 一致，支持元组
True
```

### 注意事项

- 直接转调 `str.startswith`，因此空字符串前缀返回 `True`，也支持前缀元组。
- 区分大小写。
- 与 [`ends_with`](/api/string/ends_with) 配对。
