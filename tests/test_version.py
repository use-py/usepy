import importlib.metadata

import usepy


def test_version_matches_installed_metadata():
    assert usepy.__version__ == importlib.metadata.version("usepy")
