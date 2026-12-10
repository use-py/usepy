---
outline: deep
---

# deep_merge
递归合并多个字典，嵌套字典逐层合并，非字典值后覆盖前。

```python
from usepy import deep_merge
```

### 签名

```python
def deep_merge(*dicts: Dict[str, Any]) -> Dict[str, Any]
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `*dicts` | `Dict[str, Any]` | 可变参数 | 要合并的字典，从左到右依次覆盖 |

### 返回值

- `Dict[str, Any]`: 深度合并后的新字典；不传参数时返回 `{}`

### 例子

```python
>>> deep_merge({'a': {'b': 1}}, {'a': {'c': 2}})
{'a': {'b': 1, 'c': 2}}
>>> deep_merge({'a': 1, 'b': 2}, {'b': 3, 'c': 4})
{'a': 1, 'b': 3, 'c': 4}
>>> deep_merge({'a': [1, 2]}, {'a': [3, 4]})  # 列表不递归，整体覆盖
{'a': [3, 4]}
>>> deep_merge({'a': 1}, {'b': 2}, {'c': 3})
{'a': 1, 'b': 2, 'c': 3}
>>> deep_merge()
{}
```

### 注意事项

- 使用 `copy.deepcopy`，返回结果与原字典完全隔离，修改嵌套结构不会回写原始输入。
- 只有两侧都是 `dict` 时才递归；列表、集合、元组等一律整体覆盖，不做合并。
- 与 [`merge_dicts`](/api/dict/merge_dicts) 的区别：`merge_dicts` 只做一层更新，本函数会深入嵌套字典。
