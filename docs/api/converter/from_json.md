---
outline: deep
---

# from_json
将 JSON 字符串解析为 Python 对象，解析失败时返回默认值。

```python
from usepy import from_json
```

### 签名

```python
def from_json(json_string: str, default: Any = None) -> Any
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `json_string` | `str` | 必填 | 要解析的 JSON 字符串 |
| `default` | `Any` | `None` | 解析失败时返回的值 |

### 返回值

- `Any`: 解析出的 Python 对象；解析失败时返回 `default`

### 异常

本函数不会抛出异常，`json.JSONDecodeError` 和 `TypeError` 都会被捕获并返回 `default`。

### 例子

```python
>>> from_json('{"a": 1, "b": 2}')
{'a': 1, 'b': 2}
>>> from_json('[1, 2, 3]')
[1, 2, 3]
>>> from_json('invalid json', default={})
{}
>>> from_json(None, default=[])
[]
>>> from_json('null')  # 合法 JSON，返回 None
None
```

### 注意事项

- `'null'` 是合法 JSON，会解析成 `None`；这与"解析失败返回 `default`"是两种情况，无法通过返回值区分。
- 传入 `None` 会因类型不符而返回 `default`，不会抛异常。
- 与 [`to_json`](/api/converter/to_json) 配对使用，可以完成对象的往返序列化。
