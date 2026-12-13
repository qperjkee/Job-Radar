import importlib

import pytest

SUBPACKAGES = ["sources", "adapters", "enrichment", "matching", "bot", "db", "scheduler"]


@pytest.mark.parametrize("name", SUBPACKAGES)
def test_subpackage_imports(name: str) -> None:
    importlib.import_module(f"jobradar.{name}")
