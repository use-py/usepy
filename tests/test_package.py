import usepy


def test_all_declared_names_are_importable():
    for name in usepy.__all__:
        assert hasattr(usepy, name), f"usepy.__all__ declares missing export: {name}"


def test_star_import_exposes_every_declared_name():
    namespace = {}
    exec("from usepy import *", namespace)  # noqa: S102 - intentional star import

    for name in usepy.__all__:
        assert name in namespace, f"star import missed declared export: {name}"
