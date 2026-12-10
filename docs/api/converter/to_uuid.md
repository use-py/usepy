---
outline: deep
---

# to_uuid
生成 UUID 字符串，支持 v1、v3、v4、v5。

```python
from usepy import to_uuid
```

### 签名

```python
def to_uuid(version: int = 4, namespace: Optional[uuid.UUID] = None, name: Optional[str] = None) -> str
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `version` | `int` | `4` | UUID 版本，可选 `1`、`3`、`4`、`5` |
| `namespace` | `Optional[uuid.UUID]` | `None` | v3/v5 使用的命名空间 |
| `name` | `Optional[str]` | `None` | v3/v5 使用的名称 |

### 返回值

- `str`: 36 个字符的 UUID 字符串

### 异常

- `ValueError`: `version` 不在 `1/3/4/5` 中，或 v3/v5 缺少 `namespace`/`name`

### 例子

```python
>>> len(to_uuid())
36
>>> u = to_uuid(version=1)  # 基于时间戳，每次不同
>>> len(u), u.count('-')
(36, 4)
>>> import uuid
>>> to_uuid(version=3, namespace=uuid.NAMESPACE_DNS, name='example.com')
'9073926b-929f-31c2-abc9-fad77ae3e8eb'
>>> to_uuid(version=5, namespace=uuid.NAMESPACE_DNS, name='example.com') == \
... to_uuid(version=5, namespace=uuid.NAMESPACE_DNS, name='example.com')
True
```

### 注意事项

- v3 和 v5 是确定性算法，同样的 `namespace` + `name` 每次得到相同结果；v1 和 v4 每次不同。
- UUID v1 每次调用输出不同，文档示例不要断言具体值。
- v3 与 v5 的区别是哈希算法（MD5 vs SHA-1），选哪个取决于是否需要与外部系统保持一致。
- 返回值是 `str`，需要 `uuid.UUID` 对象时自行用 `uuid.UUID(result)` 转换。
