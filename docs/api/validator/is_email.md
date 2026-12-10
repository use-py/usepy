---
outline: deep
---

# is_email
检查字符串是否为基本合法的邮箱地址。

```python
from usepy import is_email
```

### 签名

```python
def is_email(email: str) -> bool
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `email` | `str` | 必填 | 要检查的邮箱字符串 |

### 返回值

- `bool`: 符合基本邮箱格式返回 `True`，否则返回 `False`

### 例子

```python
>>> is_email('user@example.com')
True
>>> is_email('user.name@domain.co.uk')
True
>>> is_email('test+tag@gmail.com')
True
>>> is_email('invalid.email')
False
>>> is_email('user@domain')  # 缺少顶级域
False
>>> is_email('')
False
>>> is_email(None)  # 空值直接返回 False，不抛异常
False
```

### 注意事项

- 使用正则 `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$`，只做基本格式校验，不验证域名是否存在。
- 不支持国际化邮箱（中文、emoji 等）和带引号的本地部分。
- 空字符串、`None` 都返回 `False`，不抛异常。
