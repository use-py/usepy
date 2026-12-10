---
outline: deep
---

# Debounce
防抖装饰器类，`debounce(delay)` 返回的其实就是它的实例。

```python
from usepy import Debounce
```

### 签名

```python
class Debounce:
    def __init__(self, delay: float): ...
    def __call__(self, func): ...
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `delay` | `float` | 必填 | 静默等待秒数 |

### 例子

```python
>>> import time
>>> results = []
>>> debounced = Debounce(delay=0.1)
>>>
>>> @debounced
... def record(value):
...     results.append(value)
>>>
>>> record('a')
>>> record('b')
>>> time.sleep(0.15)
>>> results
['b']
```

### 注意事项

- 一个实例内部只有一个 `threading.Timer` 和锁，因此同一个实例装饰多个函数时会共享计时状态，容易互相取消。需要独立防抖请为每个函数调用一次 `debounce()`。
- 日常使用建议直接用 [`debounce`](/api/decorator/debounce)，本类主要便于类型标注或子类化。
