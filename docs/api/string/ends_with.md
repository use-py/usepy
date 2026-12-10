---
outline: deep
---

# ends_with
判断字符串是否以指定后缀结尾。

```python
from usepy import ends_with
```

### 签名

```python
def ends_with(string: str, suffix: str) -> bool
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `string` | `str` | 必填 | 要检查的字符串 |
| `suffix` | `str` | 必填 | 后缀 |

### 返回值

- `bool`: 以 `suffix` 结尾返回 `True`，否则返回 `False`

### 例子

```python
>>> ends_with('hello world', 'world')
True
>>> ends_with('hello world', 'hello')
False
>>> ends_with('hello', '')
True
```

### 注意事项

- 直接转调 `str.endswith`，空后缀返回 `True`，同样支持后缀元组。
- 区分大小写。
- 与 [`starts_with`](/api/string/starts_with) 配对。
