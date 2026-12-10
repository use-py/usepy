---
outline: deep
---

# is_json
检查字符串是否为合法 JSON。

```python
from usepy import is_json
```

### 签名

```python
def is_json(json_string: str) -> bool
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `json_string` | `str` | 必填 | 要检查的字符串 |

### 返回值

- `bool`: 能被 `json.loads` 解析返回 `True`，否则返回 `False`

### 例子

```python
>>> is_json('{"key": "value"}')
True
>>> is_json('[1, 2, 3]')
True
>>> is_json('null')  # JSON 标量也算合法
True
>>> is_json('true')
True
>>> is_json('123')
True
>>> is_json('not json')
False
>>> is_json('{')
False
>>> is_json('')  # 空字符串不是合法 JSON
False
>>> is_json(None)
False
```

### 注意事项

- 判断标准是"能否被 `json.loads` 解析"，所以 `'null'`、`'true'`、`'123'`、`'"string"'` 都返回 `True`。
- 空字符串 `''` 返回 `False`，不要和"空对象"混淆。
- 与 [`from_json`](/api/converter/from_json) 的关系：本函数只判断合法性，不返回解析结果。
