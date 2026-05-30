"""Run all extension tests without any third-party dependency.

    python run_tests.py

(For richer output you can also use `pytest` if it's installed.)
"""
import importlib, pathlib, sys, traceback

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))


class _DummyRaises:
    """Minimal stand-in for pytest.raises so tests run without pytest."""
    def __init__(self, exc): self.exc = exc
    def __enter__(self): return self
    def __exit__(self, et, ev, tb):
        if et is None:
            raise AssertionError(f"expected {self.exc.__name__}")
        return issubclass(et, self.exc)


def _ensure_pytest():
    try:
        import pytest  # noqa
    except ImportError:
        import types
        stub = types.ModuleType("pytest")
        stub.raises = lambda exc: _DummyRaises(exc)
        sys.modules["pytest"] = stub


def main():
    _ensure_pytest()
    tests_dir = pathlib.Path(__file__).resolve().parent / "tests"
    sys.path.insert(0, str(tests_dir))
    passed = failed = 0
    for path in sorted(tests_dir.glob("test_*.py")):
        mod = importlib.import_module(path.stem)
        for name in sorted(vars(mod)):
            if name.startswith("test_"):
                try:
                    getattr(mod, name)()
                    print(f"PASS {path.stem}.{name}")
                    passed += 1
                except Exception:
                    print(f"FAIL {path.stem}.{name}")
                    traceback.print_exc()
                    failed += 1
    print(f"\n{passed} passed, {failed} failed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
