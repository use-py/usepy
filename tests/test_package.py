import importlib

import usepy

SUBPACKAGES = ("list", "dict", "string", "decorator", "validator", "converter", "date", "misc")


def test_all_declared_names_are_importable():
    for name in usepy.__all__:
        assert hasattr(usepy, name), f"usepy.__all__ declares missing export: {name}"


def test_star_import_exposes_every_declared_name():
    namespace = {}
    exec("from usepy import *", namespace)  # noqa: S102 - intentional star import

    for name in usepy.__all__:
        assert name in namespace, f"star import missed declared export: {name}"


def test_all_matches_union_of_subpackage_exports():
    exported = set()
    for name in SUBPACKAGES:
        exported.update(importlib.import_module(f"usepy.{name}").__all__)

    declared = usepy.__all__
    assert len(declared) == len(set(declared)), (
        f"usepy.__all__ has duplicates: {sorted({n for n in declared if declared.count(n) > 1})}"
    )
    assert set(declared) == exported, (
        f"missing from usepy.__all__: {sorted(exported - set(declared))}; "
        f"not exported by any subpackage: {sorted(set(declared) - exported)}"
    )
