---
outline: deep
---

# AdDict
继承自内置 `dict` 的字典类，支持用点号访问和赋值数据。

```python
from usepy import AdDict
```

### 签名

```python
class AdDict(dict):
    def __init__(self, *args, **kwargs): ...
```

构造参数与 `dict()` 一致：可以传入另一个映射、键值对可迭代对象或关键字参数。

### 例子

```python
>>> d = ad_dict({'a': 1, 'b': {'c': 2}})
>>> d.a
1
>>> d.b.c
2
>>> d.name = 'usepy'  # 点号赋值
>>> d.name
'usepy'
>>> d.e.f = 4  # 不存在的路径会自动创建嵌套 AdDict
>>> d
{'a': 1, 'b': {'c': 2}, 'name': 'usepy', 'e': {'f': 4}}
>>> plain = d.to_dict()  # 还原为普通 dict
>>> plain
{'a': 1, 'b': {'c': 2}, 'name': 'usepy', 'e': {'f': 4}}
>>> type(plain['b']) is dict
True
```

### 注意事项

- 初始化或赋值时，嵌套的 `dict`、`list`、`tuple` 会被递归包装：`dict` 变成 `AdDict`，列表和元组保持原类型、但其中的 dict 元素也会被包装；`to_dict()` 会反向还原成普通结构。
- 属性访问与 `dict` 自身的方法共用命名空间：`items`、`keys`、`values`、`get`、`update`、`copy` 等方法名不能用点号赋值当数据键（会抛 `AttributeError: ... is read-only`），这些场景请用下标写法 `d['items'] = ...`；反过来，用下标存进去的同名键也无法通过点号读取（点号优先返回方法）。
- `freeze()` 冻结后不能新增 key（抛 `KeyError`），已有 key 仍可修改；`unfreeze()` 解除冻结。
- `update()` 对"双方都是 dict"的同名字段是深合并语义（递归更新），`dict` 值覆盖标量值时也是直接覆盖。
