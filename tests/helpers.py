"""Load lecture modules whose file names start with a digit (not importable by name)."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_module(filename: str):
    """Import ROOT/filename and return the module object."""
    path = ROOT / filename
    spec = importlib.util.spec_from_file_location(path.stem.lstrip("0123456789_") or "mod", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
