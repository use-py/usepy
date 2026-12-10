---
outline: deep
---

# memoize
缓存函数调用结果，相同参数再次调用时直接返回缓存值，支持异步函数。

```python
from usepy import memoize
```

### 签名

```python
def memoize(func: Callable) -> Callable
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `func` | `Callable` | 必填 | 要缓存的函数 |

### 返回值

- `Callable`: 带缓存的包装函数，额外提供 `cache_clear()` 方法

### 例子

```python
>>> calls = 0
>>>
>>> @memoize
... def expensive(n):
...     global calls
...     calls += 1
...     return n * n
>>>
>>> expensive(5)
25
>>> expensive(5)  # 命中缓存，不再计算
25
>>> calls
1
>>> expensive(6)  # 参数不同，重新计算
36
>>> expensive.cache_clear()  # 手动清空缓存
>>> expensive(5)
25
>>> calls
3
```

### 注意事项

- 缓存键由 `pickle` 序列化 `(args, frozenset(kwargs.items()))` 后取 MD5，因此参数必须可被 `pickle` 序列化。
- 关键字参数不区分顺序：`f(a=1, b=2)` 与 `f(b=2, a=1)` 命中同一缓存。
- 缓存保存在闭包里、没有容量上限，长期运行且参数空间很大时请自行定期调用 `cache_clear()`。
- 只缓存"成功返回"的结果，抛异常的调用不会被缓存。
