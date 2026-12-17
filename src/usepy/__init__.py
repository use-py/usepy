from importlib.metadata import PackageNotFoundError, version as _version

try:
    __version__ = _version("usepy")
except PackageNotFoundError:
    __version__ = "0.0.0"

from .list import *
from .dict import *
from .string import *
from .decorator import *
from .validator import *
from .converter import *
from .date import *
from .misc import *

__all__ = [
    # list
    "chunk",
    "count_by",
    "compact",
    "difference",
    "flatten",
    "flatten_deep",
    "every",
    "some",
    "sample",
    "shuffle",
    "without",
    "uniq",
    "union",
    "key_by",
    "zip_tuple",
    "zip_dict",
    "first",
    "last",
    # New functions
    "group_by",
    "find",
    "find_index",
    "intersection",
    "partition",
    "take",
    "take_right",
    "drop",
    "drop_right",
    "nth",
    # dict
    "AdDict",
    "sort_by_key",
    "sort_by_value",
    "merge_dicts",
    # New functions
    "pick",
    "omit",
    "get",
    "deep_merge",
    "map_keys",
    "map_values",
    "invert",
    # string
    "camel_case",
    "capitalize",
    "kebab_case",
    "left",
    "lower_case",
    "middle",
    "middle_batch",
    "pascal_case",
    "right",
    "snake_case",
    # New functions
    "trim",
    "trim_start",
    "trim_end",
    "truncate",
    "starts_with",
    "ends_with",
    "repeat",
    "pad_start",
    "pad_end",
    # decorator
    "retry",
    "catch_error",
    "singleton",
    "throttle",
    # New decorators
    "debounce",
    "Debounce",
    "memoize",
    # validator
    "is_url",
    "is_async_function",
    "is_empty",
    "is_email",
    "is_json",
    "is_number",
    # converter
    "to_list",
    "to_md5",
    "to_string",
    "to_set",
    "to_bool",
    # New functions
    "to_int",
    "to_float",
    "to_json",
    "from_json",
    "to_uuid",
    # date
    "parse",
    "format",
    "now",
    "timestamp",
    "to_datetime",
    # New functions
    "is_today",
    "is_yesterday",
    "is_tomorrow",
    "add_days",
    "add_months",
    "diff_days",
    # misc
    "dynamic_import",
    "get_function_name",
]
