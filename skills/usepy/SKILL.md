---
name: usepy
description: "当需要在 Python 项目中使用 usepy 的列表、字典、字符串、日期、类型转换、校验、装饰器或动态导入工具时使用；按分类路由到真实的公开 API，包含 Python 3.11+ 安装、导入方式、最小示例、常见坑和验证命令。"
---

<!-- 可复用模板：保留下面 10 个二级标题，替换包名、版本、API 事实与示例即可。 -->

# usepy

基准版本：**usepy 0.5.3**（对应 2026-12-28 的 `main`，发布 commit `7468c83`）。Python 下限 **3.11**。
本文件以仓库 `src/`、`pyproject.toml`、`tests/` 和文档分支为准。usepy 不是单一框架库，而是八个公开分类的“路由型”工具箱；先按数据类型选分类，再查该分类的公开 API。

## When to use / When not to use

**适合使用：**

- 需要一组无外部服务依赖的 Python 纯函数，集中处理列表、字典和字符串的常见变换。
- 项目已经重复实现 `chunk`、`group_by`、`pick`、`snake_case`、`parse`、`to_int` 这类小工具，想统一导入和边界行为。
- 需要轻量的同步/异步重试、记忆化、节流、防抖或单例装饰器，并能接受它们只在当前进程内生效。
- 需要日期解析/格式化/加减、基础格式校验或安全类型转换，但不想引入大型框架。

**不适合使用：**

- 需要 FastAPI、Flask、Django 等 Web 集成、Request/Response 钩子、路由缓存或中间件：usepy 不提供。
- 需要缓存后端、数据库、消息队列、连接池、配置中心或插件系统：usepy 没有 backend/plugin 架构。
- 需要分布式锁、全局限流或跨进程单例：`singleton`、`throttle`、`debounce`、`memoize` 都只在当前解释器进程内工作。
- 需要完整自然语言日期解析：`parse` 只尝试有限的内置格式组合，不是任意格式解析器。
- 需要密码学安全的摘要：`to_md5` 只是 MD5 十六进制摘要，不能用于口令或签名。

## Install & prerequisites

```bash
# shell：usepy 没有 extras
python -m pip install "usepy==0.5.3"
```

前置条件：

- Python `>=3.11,<4.0`；`pyproject.toml` 的 `python = "^3.11"`，classifiers 与 CI 覆盖 3.11、3.12。
- 唯一运行时依赖是 `typing-extensions>=4.5.0,<5.0.0`；没有服务、驱动或 extras。
- 安装后用 `usepy.__version__` 读取版本（自 0.5.2 起提供，值来自 `importlib.metadata.version("usepy")`，元数据缺失时回退 `0.0.0`）。

## Quick start

```python
# file: quickstart.py
from usepy import (
    AdDict,
    chunk,
    format,
    get_function_name,
    is_email,
    memoize,
    parse,
    snake_case,
    to_int,
)

calls = 0


@memoize
def double(value: int) -> int:
    global calls
    calls += 1
    return value * 2


config = AdDict({"database": {"host": "localhost"}})
double(3)
double(3)


def current_function_name() -> str:
    return get_function_name()


print(
    "routing ok:",
    chunk([1, 2, 3, 4, 5], 2),
    config.database.host,
    snake_case("HTTPRequest"),
    format(parse("2023-04-01 12:30:45"), "%Y-%m-%d"),
    to_int("12"),
    is_email("user@example.com"),
    calls,
    current_function_name(),
)
```

预期输出：

```text
routing ok: [[1, 2], [3, 4], [5]] localhost http_request 2023-04-01 12 True 1 current_function_name
```

## Decorator

usepy 的装饰器都在 `usepy.decorator`，公开 7 个名字。工厂型装饰器必须带调用括号，只有 `@memoize`、`@singleton` 直接接收函数或类。

| API | 调用形式 | 关键行为 |
| --- | --- | --- |
| `memoize` | `@memoize` | 按位置参数和关键字参数做进程内缓存；同步/异步函数都支持；包装器有 `cache_clear()`。 |
| `retry` | `@retry(max_attempts=3, retry_interval=1, retry_exceptions=None)` | 同步/异步都支持；最后一次失败抛 `usepy.decorator.retry.MaxRetryError`；默认捕获 `Exception`。 |
| `catch_error` | `@catch_error(return_val=None)` | 仅适合同步函数；捕获 `Exception`、记 `logging.debug` 并返回 `return_val`。 |
| `singleton` | `@singleton` | 装饰类；首次构造后复用同一实例，后续构造参数被忽略。 |
| `throttle` | `@throttle(delay=2)` | 同步/异步函数都支持；进程内节流；被抑制的调用返回 `None`，初始调用可立即执行。 |
| `debounce` | `@debounce(delay=0.5)` | 进程内防抖；立即返回 `None`，只有最后一次调用会在延时后执行；同步分支在计时器线程执行，异步分支在调用方事件循环执行（loop 提前关闭则取消）。 |
| `Debounce` | `@Debounce(delay=0.5)` | 与 `debounce` 相同的类形式，可复用同一个装饰器实例。 |

```python
# file: decorator_minimal.py
from usepy import memoize, retry

calls = 0
attempts = 0


@memoize
def square(value: int) -> int:
    global calls
    calls += 1
    return value * value


@retry(max_attempts=2, retry_interval=0)
def flaky() -> str:
    global attempts
    attempts += 1
    if attempts == 1:
        raise ValueError("temporary")
    return "ok"


print(square(4), square(4), calls)
print(flaky(), attempts)
```

预期输出：

```text
16 16 1
ok 2
```

## FastAPI

usepy 0.5.3 不提供 FastAPI 集成、路由缓存或 Request/Response 钩子，这一节在这里是明确的“不适用”边界。Web 项目可以在路由函数里直接调用 usepy 的纯函数；如果需要 FastAPI 缓存接入，应选 `use-cache` 的 FastAPI 集成，而不是 usepy。

## Backend choices

usepy 没有可插拔 backend、连接或初始化步骤；“选择 backend”在这里等价于按输入数据类型选择公开分类。每个分类都支持 `from usepy import <name>` 和 `from usepy.<category> import <name>` 两种显式导入；后者能避免 `format`、`get`、`parse` 等同名符号污染。

**列表：`usepy.list`（28 个公开名）**

索引：`chunk`、`count_by`、`compact`、`difference`、`flatten`、`flatten_deep`、`every`、`some`、`sample`、`shuffle`、`without`、`uniq`、`union`、`key_by`、`zip_tuple`、`zip_dict`、`first`、`last`、`group_by`、`find`、`find_index`、`intersection`、`partition`、`take`、`take_right`、`drop`、`drop_right`、`nth`

```python
# file: routes/list_minimal.py
from usepy.list import group_by, take

people = [
    {"name": "Ada", "team": "core"},
    {"name": "Lin", "team": "web"},
    {"name": "Mika", "team": "core"},
]

print(group_by(people, lambda person: person["team"]))
print(take(people, 1))
```

预期输出：

```text
{'core': [{'name': 'Ada', 'team': 'core'}, {'name': 'Mika', 'team': 'core'}], 'web': [{'name': 'Lin', 'team': 'web'}]}
[{'name': 'Ada', 'team': 'core'}]
```

**字典：`usepy.dict`（11 个公开名）**

索引：`AdDict`、`sort_by_key`、`sort_by_value`、`merge_dicts`、`pick`、`omit`、`get`、`deep_merge`、`map_keys`、`map_values`、`invert`

```python
# file: routes/dict_minimal.py
from usepy.dict import AdDict, deep_merge, get, pick

config = AdDict({"database": {"host": "localhost"}})
payload = {"id": 1, "name": "Ada", "active": True}

print(config.database.host)
print(get({"a": {"b": 1}}, "a.b"))
print(deep_merge({"a": {"b": 1}}, {"a": {"c": 2}}))
print(pick(payload, ["id", "name"]))
```

预期输出：

```text
localhost
1
{'a': {'b': 1, 'c': 2}}
{'id': 1, 'name': 'Ada'}
```

**字符串：`usepy.string`（19 个公开名）**

索引：`camel_case`、`capitalize`、`kebab_case`、`left`、`lower_case`、`middle`、`middle_batch`、`pascal_case`、`right`、`snake_case`、`trim`、`trim_start`、`trim_end`、`truncate`、`starts_with`、`ends_with`、`repeat`、`pad_start`、`pad_end`

```python
# file: routes/string_minimal.py
from usepy.string import middle_batch, snake_case, truncate

print(snake_case("HTTPRequest"))
print(truncate("hello world this is long", 15))
print(middle_batch("abc123def456abc789def", "abc", "def"))
```

预期输出：

```text
http_request
hello world ...
['123', '789']
```

**日期：`usepy.date`（11 个公开名）**

索引：`parse`、`format`、`now`、`timestamp`、`to_datetime`、`is_today`、`is_yesterday`、`is_tomorrow`、`add_days`、`add_months`、`diff_days`

```python
# file: routes/date_minimal.py
from datetime import date

from usepy.date import add_months, diff_days, format, parse

print(format(parse("2023-04-01 12:30:45"), "%Y-%m-%d"))
print(diff_days("2023-01-10", "2023-01-05"))
print(add_months(date(2023, 1, 31), 1))
```

预期输出：

```text
2023-04-01
5
2023-02-28
```

**转换：`usepy.converter`（10 个公开名）**

索引：`to_list`、`to_md5`、`to_string`、`to_set`、`to_bool`、`to_int`、`to_float`、`to_json`、`from_json`、`to_uuid`

```python
# file: routes/converter_minimal.py
from usepy.converter import from_json, to_bool, to_int

print(to_bool("on"), to_int("not-a-number", 0), from_json('{"a": 1}'))
```

预期输出：

```text
True 0 {'a': 1}
```

**校验：`usepy.validator`（6 个公开名）**

索引：`is_async_function`、`is_url`、`is_empty`、`is_email`、`is_json`、`is_number`

```python
# file: routes/validator_minimal.py
from usepy.validator import is_email, is_empty, is_json, is_number, is_url

print(is_url("https://example.com"))
print(is_email("user@example.com"))
print(is_empty("  "), is_json("[1, 2]"), is_number("1e3"))
```

预期输出：

```text
True
True
True True True
```

**装饰器：`usepy.decorator`（7 个公开名）**

索引：`retry`、`catch_error`、`singleton`、`throttle`、`debounce`、`Debounce`、`memoize`

```python
# file: routes/decorator_minimal.py
from usepy.decorator import singleton


@singleton
class Service:
    pass


print(Service() is Service())
```

预期输出：

```text
True
```

**运行时杂项：`usepy.misc`（2 个公开名）**

索引：`get_function_name`、`dynamic_import`

```python
# file: routes/misc_minimal.py
from usepy.misc import dynamic_import, get_function_name


def current_function_name() -> str:
    return get_function_name()


module, function = dynamic_import("json.dumps")
print(module.__name__, function.__name__, current_function_name())
```

预期输出：

```text
json dumps current_function_name
```

## Configuration matrix

usepy 没有初始化对象或配置文件；下表只列会影响调用结果的默认值/边界。

| 分类 | 公开数 | 默认值与边界 |
| --- | ---: | --- |
| `usepy.list` | 28 | `take/drop` 默认 `n=1`，`n <= 0` 时 `take` 返回 `[]`、`drop` 返回原列表副本；`sample` 默认 `count=1` 且返回单个值，`count>1` 才返回列表；`uniq` 默认保序；`flatten` 默认只展开一层。 |
| `usepy.dict` | 11 | `sort_by_key/sort_by_value` 默认升序；`get` 的默认值是 `None`，路径支持点字符串或 key 列表；`deep_merge` 递归合并嵌套字典。 |
| `usepy.string` | 19 | `capitalize` 只把首字符大写、其余小写；`truncate` 默认 `length=30, omission="..."`；`middle/middle_batch` 的起止标记可省略；`pad_start/pad_end` 默认空格填充。 |
| `usepy.date` | 11 | `format` 默认 `"%Y-%m-%d %H:%M:%S"`；`timestamp` 默认当前时间、10 位；`parse` 可传精确 `fmt`，否则只尝试内置格式。 |
| `usepy.converter` | 10 | 安全转换失败时通常返回调用方给的 `default`（默认 `None`）；`to_json` 默认紧凑输出、保留非 ASCII；`to_uuid` 默认 v4。 |
| `usepy.validator` | 6 | `is_url` 默认只允许 HTTP/HTTPS，要求 http/https 的 netloc 非空且拒绝含空白的 URL（不做 DNS/主机名校验）；`is_empty` 把空白字符串、空容器、`0`、`False` 都视为空；`is_number(True)` 为 `True`。 |
| `usepy.decorator` | 7 | `retry` 默认 3 次、间隔 1 秒；`catch_error` 默认返回 `None`；节流/防抖延时由调用方必填。 |
| `usepy.misc` | 2 | 无配置；`dynamic_import` 返回 `(module, attribute)`，找不到属性时 attribute 为 `None`，导入失败抛 `ImportError` 且不残留 `sys.path` 修改。 |

## Common pitfalls

1. **顶层 `__all__` 已是完整分类索引**：`usepy.__all__` 含全部 94 个名字（八个分类 `__all__` 的并集），`from usepy import *` 会一次性拿到全部公开 API。注意它仍会遮蔽同名内置函数，详见下一条。
2. **`format`、`get`、`parse`、`find` 会遮蔽同名内置函数/局部函数**：在模块里同时使用内置 `format`/`get` 或本地 `parse` 时，优先写 `from usepy.date import format as format_datetime` 这类别名。
3. **工厂装饰器不要漏括号**：`@retry(...)`、`@catch_error(...)`、`@throttle(...)`、`@debounce(...)` 都需要参数；`@memoize`、`@singleton` 则直接使用。
4. **`throttle`/`debounce` 的返回语义不是返回值缓存**：被节流的调用返回 `None`；防抖包装器立即返回 `None`。同步函数的防抖在 `threading.Timer` 线程执行；异步函数的防抖在调用方事件循环/线程中通过 `call_later` 调度，若 loop 在延迟到期前关闭，这次调用会被取消、不再执行。不要依赖包装器返回值确认副作用完成。
5. **`retry` 最后一次抛的是自己的 `MaxRetryError`**：它把最后一次原始异常写进消息，但抛出类型已改变；只希望吞错时改用 `catch_error`。
6. **`catch_error` 不保留异步语义**：它使用普通同步 wrapper，不能可靠捕获 `await` 阶段的异常；异步函数请显式 `try/except`，或组合支持异步的重试。
7. **`singleton` 在构造后忽略参数**：`Service(1)` 与 `Service(2)` 返回同一对象，第二次参数不会重新初始化实例。
8. **安全转换和 JSON 边界不同**：`to_int/to_float/from_json` 失败会返回 `default`；`to_json` 遇到不可 JSON 序列化对象会直接抛异常，不会静默降级。
9. **转换会改变形状**：`to_list("abc")` 得到字符列表 `["a", "b", "c"]`；`to_string([1, 2])` 得到 `"1, 2"`；`to_set` 需要元素可哈希。
10. **`is_empty` 与 `is_number` 的布尔语义容易误用**：`is_empty(0)`、`is_empty(False)` 都是 `True`；同时 `is_number(True)` 也是 `True`，因为 `bool` 是 `int` 子类。
11. **`parse` 不是自由格式解析器**：未传 `fmt` 时只尝试源码中列出的日期/时间组合；未知格式会抛 `ValueError`。时间戳转换使用本机本地时区。
12. **`AdDict` 缺失属性会创建子节点**：读取 `config.missing` 会得到新的 `AdDict`，不是普通字典的 `KeyError`；需要严格或可序列化结果时用 `to_dict()`、`freeze()` 或普通 `dict`。
13. **随机函数不要用于稳定快照**：`sample`、`shuffle` 使用随机顺序；测试断言应先固定随机种子或只检查集合/成员关系。
14. **`to_md5` 不是安全哈希**：它适合缓存键或内容指纹，不适合密码存储、签名或对抗性场景。

## Validation

仓库自身基线（在仓库根目录执行）：

```bash
# shell
python -m pip install pytest
python -m pytest -q tests
```

预期（0.5.3、Python 3.11）：`538 passed`。

隔离环境验证（不要复用仓库虚拟环境）：

```bash
# shell
python3.11 -m venv /tmp/usepy-skill-venv
/tmp/usepy-skill-venv/bin/python -m pip install -e .
/tmp/usepy-skill-venv/bin/python -c 'import usepy; print(usepy.__version__)'
```

如果验证发布版，把最后一行安装替换为 `pip install "usepy==0.5.3"`。预期版本输出 `0.5.3`。

公开 API 审计脚本：

```python
# file: check_public_api.py
from usepy import converter, date, decorator, dict as dict_utils
from usepy import list as list_utils, misc, string, validator

PUBLIC_MODULES = {
    converter: 10,
    date: 11,
    decorator: 7,
    dict_utils: 11,
    list_utils: 28,
    misc: 2,
    string: 19,
    validator: 6,
}

total = 0
for module, expected_count in PUBLIC_MODULES.items():
    assert len(module.__all__) == expected_count, (module.__name__, module.__all__)
    for name in module.__all__:
        assert hasattr(module, name), f"{module.__name__} is missing {name}"
    total += expected_count

assert total == 94
print(f"public API OK: {total} names")
```

预期：`public API OK: 94 names`。

接入后的行为验收：

- 执行 Quick start，输出与文档一致，`memoize` 的计数为 1。
- 执行 `Backend choices` 下的八个 `# file: routes/*_minimal.py` 示例，逐段输出与文档一致。
- 逐项核对上文每个公开名字都能从对应 `usepy.<category>.__all__` 与顶层 `usepy` 显式导入；顶层 `from usepy import *` 应得到全部 94 个 `usepy.__all__` 名字。

## Version & compatibility

- **基准**：`usepy 0.5.3`，发布 commit `7468c83`（2026-12-28）；MIT，纯 Python wheel。
- **0.5.3 相对 0.5.2 的兼容变化**：修复 issue #55 的 5 个边界行为问题：`capitalize` 仅将首字符大写；异步 `debounce` 改在调用方事件循环调度（loop 提前关闭会取消待执行调用）；`dynamic_import` 对无法解析的名称抛 `ImportError` 且失败不残留 `sys.path` 修改；`take`/`drop` 在 `n <= 0` 时分别返回 `[]` / 原列表副本；`is_url` 对 http/https 要求 netloc 非空并拒绝空白（自定义 scheme 保持原行为）。
- **0.5.2 相对 0.5.1 的兼容变化**：纯新增，无破坏性改动。新增顶层 `usepy.__version__`，从 `importlib.metadata` 读取安装版本，元数据缺失时回退 `0.0.0`；该名字不进入 `__all__`。
- **0.5.1 相对 0.5.0 的兼容变化**：纯新增，无破坏性改动。顶层 `__all__` 从 49 个补全到 94 个（八个分类 `__all__` 的并集，无重名、无多余），`from usepy import *` 不再缺失 `trim`、`find`、`get` 等 45 个名字。
- **0.5.0 相对 0.4.21 的兼容变化**：Python 下限从 3.7 提升到 3.11；八个分类的公开名从 49 个增加到 94 个；`throttle` 增加 async 函数支持；顶层 `__all__` 中不存在的 `zip_` 已改为实际存在的 `zip_tuple`（0.4.21 的 `from usepy import *` 会因 `zip_` 不存在而抛 `AttributeError`）。
- **Python 边界**：`pyproject.toml` 要求 `^3.11`，即 `>=3.11,<4.0`；classifiers 和 CI 只声明/覆盖 3.11、3.12。
- **依赖边界**：唯一运行时依赖为 `typing-extensions>=4.5.0`；没有可选 extras，也没有第三方日期解析依赖。
- **版本读取**：使用 `usepy.__version__`（自 0.5.2 起提供）；等价写法是 `importlib.metadata.version("usepy")`。项目仍是 0.x，minor 版本可能承载 breaking change。
- **导入兼容**：八个分类共 94 个公开名都可通过 `from usepy import <name>` 显式导入；顶层 `__all__` 自 0.5.1 起也包含全部 94 个名字，`from usepy import *` 会拿到完整公开 API。
- **发布边界**：`skills/usepy/SKILL.md` 只存在于 GitHub 仓库供 `npx skills add` 读取，不会进入 wheel；wheel 只打包 `src/usepy`。
