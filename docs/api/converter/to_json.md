---
outline: deep
---

# to_json
将 Python 对象序列化为 JSON 字符串，默认不转义中文。

```python
from usepy import to_json
```

### 签名

```python
def to_json(obj: Any, indent: Optional[int] = None, ensure_ascii: bool = False) -> str
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `obj` | `Any` | 必填 | 要序列化的对象 |
| `indent` | `Optional[int]` | `None` | 缩进空格数，`None` 表示紧凑输出 |
| `ensure_ascii` | `bool` | `False` | 是否把非 ASCII 字符转义为 `\uXXXX` |

### 返回值

- `str`: 序列化后的 JSON 字符串

### 异常

- `TypeError`: 当 `obj` 含有 JSON 无法表示的类型（如 `set`、自定义对象）时抛出

### 例子

```python
>>> to_json({'a': 1, 'b': 2})
'{"a": 1, "b": 2}'
>>> to_json({'name': '张三'})  # 默认 ensure_ascii=False，保留中文
'{"name": "张三"}'
>>> to_json({'name': '张三'}, ensure_ascii=True)
'{"name": "\\u5f20\\u4e09"}'
>>> to_json({'a': 1}, indent=2)
'{\n  "a": 1\n}'
>>> to_json('hello')
'"hello"'
```

### 注意事项

- 与标准库 `json.dumps` 的唯一区别是 `ensure_ascii` 默认值为 `False`，因此中文默认原样输出。
- 不做类型转换，`set`、`datetime` 等类型仍会抛出 `TypeError`，需要先自行转换。
- 需要把 JSON 字符串读回对象时，请用 [`from_json`](/api/converter/from_json)。
