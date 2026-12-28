import asyncio
import json
import os
import sys
import threading
import time

import pytest

from usepy import (
    camel_case,
    capitalize,
    debounce,
    drop,
    dynamic_import,
    pascal_case,
    take,
)
from usepy.validator import is_url


def test_capitalize_only_upper_first_char():
    assert capitalize("hello world") == "Hello world"
    assert capitalize("don't stop") == "Don't stop"
    assert capitalize("hello-world") == "Hello-world"


def test_camel_case_and_pascal_case_unchanged():
    assert camel_case("HTTPRequest") == "httpRequest"
    assert camel_case("some whitespace") == "someWhitespace"
    assert pascal_case("HTTPRequest") == "HttpRequest"
    assert pascal_case("some whitespace") == "SomeWhitespace"


def test_take_drop_negative_n():
    assert take([1, 2, 3], -1) == []
    assert take([1, 2, 3], -2) == []
    assert drop([1, 2, 3], -1) == [1, 2, 3]
    assert drop([1, 2, 3], -2) == [1, 2, 3]


def test_take_drop_zero_and_positive_n_unchanged():
    assert take([1, 2, 3], 0) == []
    assert drop([1, 2, 3], 0) == [1, 2, 3]
    assert take([1, 2, 3], 2) == [1, 2]
    assert drop([1, 2, 3], 2) == [3]
    assert take([1, 2, 3], 10) == [1, 2, 3]
    assert drop([1, 2, 3], 10) == []


def test_dynamic_import_missing_two_part_module():
    before = list(sys.path)
    with pytest.raises(ImportError):
        dynamic_import("no_such_module.func")
    assert sys.path == before


def test_dynamic_import_missing_three_part_module_does_not_pollute_sys_path():
    before = list(sys.path)
    with pytest.raises(ImportError):
        dynamic_import("no_such_pkg.module.func")
    assert sys.path == before


def test_dynamic_import_existing_dir_failure_does_not_pollute_sys_path(
    monkeypatch, tmp_path
):
    package_dir = tmp_path / "issue55_missing_pkg"
    package_dir.mkdir()
    monkeypatch.chdir(tmp_path)
    before = list(sys.path)

    with pytest.raises(ImportError):
        dynamic_import("issue55_missing_pkg.missing_module_issue55.func")

    assert sys.path == before


def test_dynamic_import_existing_dir_success(monkeypatch, tmp_path):
    module_name = "usepy_issue55_local_mod"
    package_dir = tmp_path / "issue55_local_pkg"
    package_dir.mkdir()
    (package_dir / f"{module_name}.py").write_text(
        "def greet():\n    return 'hello'\n",
        encoding="utf-8",
    )
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(
        sys,
        "path",
        [p for p in sys.path if p not in ("", str(tmp_path), os.getcwd())],
    )

    try:
        module, function = dynamic_import(f"issue55_local_pkg.{module_name}.greet")
        assert module.__name__ == module_name
        assert function() == "hello"
        assert str(package_dir) in sys.path
    finally:
        sys.modules.pop(module_name, None)


def test_dynamic_import_dotted_and_missing_attribute():
    module, function = dynamic_import("json.dumps")
    assert module is json
    assert function is json.dumps
    assert dynamic_import("json.no_such_attr") == (json, None)


def test_debounce_async_uses_caller_loop_and_thread():
    observed = {}

    @debounce(delay=0.05)
    async def work():
        observed["loop"] = asyncio.get_running_loop()
        observed["thread"] = threading.current_thread()
        await asyncio.sleep(0)

    async def main():
        observed["caller_loop"] = asyncio.get_running_loop()
        observed["caller_thread"] = threading.current_thread()
        await work()
        await asyncio.sleep(0.12)

    asyncio.run(main())
    assert observed["loop"] is observed["caller_loop"]
    assert observed["thread"] is observed["caller_thread"]


def test_debounce_async_only_last_call_executes():
    calls = []

    @debounce(delay=0.05)
    async def record(value):
        calls.append(value)

    async def main():
        await record(1)
        await record(2)
        await record(3)
        assert calls == []
        await asyncio.sleep(0.12)

    asyncio.run(main())
    assert calls == [3]


def test_debounce_async_loop_close_cancels_pending_call():
    calls = []

    @debounce(delay=0.05)
    async def record():
        calls.append(1)

    asyncio.run(record())
    time.sleep(0.12)
    assert calls == []


def test_is_url_rejects_empty_authority():
    assert is_url("http://") is False
    assert is_url("https://?a=1") is False
    assert is_url("http:///example.com") is False


def test_is_url_rejects_whitespace():
    assert is_url("http://exa mple.com") is False
    assert is_url(" https://example.com") is False
    assert is_url("https://example.com\n") is False


def test_is_url_valid_and_custom_schemes_unchanged():
    assert is_url("http://example.com") is True
    assert is_url("https://example.com/path?q=1") is True
    assert is_url("not a url") is False
    assert is_url("mailto:user@example.com", allowed_schemes=["mailto"]) is True
    assert is_url("ftp://files.example.com", allowed_schemes=["ftp"]) is True
