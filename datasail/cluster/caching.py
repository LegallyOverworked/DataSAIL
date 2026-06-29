import builtins
import pickle
from pathlib import Path
from typing import Optional, TYPE_CHECKING
from pip._internal.utils.appdirs import user_cache_dir

if TYPE_CHECKING:
    from datasail.reader.utils import DataSet
from datasail.settings import KW_CACHE_DIR


# Sentinel: Mitigate insecure deserialization risks from caching .pkl files
class RestrictedUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        safe_builtins = {
            'dict', 'list', 'tuple', 'set', 'frozenset', 'str', 'int', 'float', 'bool', 'bytes', 'NoneType'
        }
        if module == "builtins" and name in safe_builtins:
            return getattr(builtins, name)

        if module == "collections" and name in {"defaultdict"}:
            import collections
            return collections.defaultdict

        if module == "numpy.core.multiarray" and name in {"_reconstruct", "scalar"}:
            from numpy.core.multiarray import _reconstruct, scalar
            return _reconstruct if name == "_reconstruct" else scalar

        if module == "numpy._core.multiarray" and name in {"_reconstruct", "scalar"}:
            from numpy._core.multiarray import _reconstruct, scalar
            return _reconstruct if name == "_reconstruct" else scalar

        if module == "numpy" and name in {"ndarray", "dtype", "array"}:
            import numpy
            return getattr(numpy, name)

        if module == "numpy" and (name.startswith("float") or name.startswith("int") or name.startswith("complex")):
            import numpy
            return getattr(numpy, name)

        if module == "datasail.reader.utils" and name == "DataSet":
            from datasail.reader.utils import DataSet
            return DataSet

        if module == "argparse" and name == "Namespace":
            from argparse import Namespace
            return Namespace

        if module in {"pathlib", "pathlib2"}:
            import pathlib
            if hasattr(pathlib, name):
                return getattr(pathlib, name)

        raise pickle.UnpicklingError(f"Global '{module}.{name}' is forbidden for security reasons.")


def load_from_cache(dataset: "DataSet", **kwargs) -> Optional["DataSet"]:
    """
    Load a dataset from cache.

    Args:
        dataset: dataset that probably has been stored in cache.
        **kwargs: Further arguments to the program regarding caching.

    Returns:
        The dataset if it could be loaded from cache, else none
    """
    if kwargs.get("cache", False):
        name = f"{hex(hash(dataset))[2:34]}.pkl"
        cache_dir = kwargs.get(KW_CACHE_DIR, Path(user_cache_dir("DataSAIL")))
        if (cache_file := (cache_dir / name)).is_file():
            with open(cache_file, "rb") as f:
                return RestrictedUnpickler(f).load()


def store_to_cache(dataset: "DataSet", **kwargs) -> None:
    """
    Store a clustered dataset to the cache for later reloading.

    Args:
        dataset: Dataset to store
        **kwargs: Further arguments to the program regarding caching.
    """
    if kwargs.get("cache", False):
        name = f"{hex(hash(dataset))[2:34]}.pkl"
        cache_dir = kwargs.get(KW_CACHE_DIR, Path(user_cache_dir("DataSAIL")))
        cache_dir.mkdir(parents=True, exist_ok=True)
        pickle.dump(dataset, open(cache_dir / name, "wb"))
