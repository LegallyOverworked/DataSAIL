import pickle
from pathlib import Path
from typing import Optional
from pip._internal.utils.appdirs import user_cache_dir

from datasail.reader.utils import DataSet
from datasail.settings import KW_CACHE_DIR


class RestrictedUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        safe_modules = {
            "builtins": {"dict", "list", "set", "tuple", "str", "int", "float", "bool", "NoneType", "type"},
            "datasail.reader.utils": {"DataSet"},
            "argparse": {"Namespace"},
            "numpy.core.multiarray": {"_reconstruct", "scalar"},
            "numpy._core.multiarray": {"_reconstruct", "scalar"},
            "numpy": {"dtype", "ndarray"},
        }
        if module in safe_modules and name in safe_modules[module]:
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"Global '{module}.{name}' is forbidden")


def load_from_cache(dataset: DataSet, **kwargs) -> Optional[DataSet]:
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
            return RestrictedUnpickler(open(cache_file, "rb")).load()


def store_to_cache(dataset: DataSet, **kwargs) -> None:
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
