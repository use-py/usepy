---
outline: deep
---

# debounce
防抖装饰器：连续调用时只在最后一次调用后等待 `delay` 秒再执行，支持异步函数。

```python
from usepy import debounce
```

### 签名

```python
def debounce(delay: float) -> Debounce
```

### 参数

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `delay` | `float` | 必填 | 静默等待秒数，期间再次调用会重置计时 |

### 返回值

- `Debounce`: 可调用对象，用法同普通装饰器

### 例子

```python
>>> import time
>>> results = []
>>>
>>> @debounce(delay=0.1)
... def record(value):
...     results.append(value)
>>>
>>> record(1)
>>> record(2)
>>> record(3)
>>> results  # 立即查看，尚未执行
[]
>>> time.sleep(0.15)
>>> results  # 只有最后一次调用的参数被执行
[3]
```

### 注意事项

- 被装饰函数没有返回值：包装函数总是返回 `None`，结果需要靠副作用（写列表、发请求等）拿到。
- 内部使用 `threading.Timer`，同步函数在后台线程中执行，因此不要在闭包里依赖线程本地状态。
- 异步函数通过 `asyncio.run()` 在新线程里执行，若在已有事件循环的线程中高频调用需要注意线程安全。
- 与 [`throttle`](/api/decorator/throttle) 的区别：throttle 是"固定窗口内只执行第一次"，debounce 是"停下来之后才执行"。
