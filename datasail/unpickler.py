import pickle
import builtins
import typing

class RestrictedUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if module == "builtins" and name in {"dict", "list", "tuple", "set", "int", "float", "str", "bool", "bytes"}:
            return getattr(builtins, name)
        if module in {"numpy.core.multiarray", "numpy._core.multiarray"} and name in {"_reconstruct", "scalar"}:
            try:
                import numpy.core.multiarray as multiarray
            except ImportError:
                import numpy._core.multiarray as multiarray
            return getattr(multiarray, name)
        if module == "numpy" and name in {"ndarray", "dtype", "zeros"}:
            import numpy
            return getattr(numpy, name)
        if module == "argparse" and name == "Namespace":
            from argparse import Namespace
            return Namespace
        if module == "datasail.reader.utils" and name == "DataSet":
            from datasail.reader.utils import DataSet
            return DataSet
        if module == "pathlib" and name in {"PosixPath", "WindowsPath"}:
            import pathlib
            return getattr(pathlib, name)
        if module == "collections" and name == "defaultdict":
            from collections import defaultdict
            return defaultdict
        if module == "functools" and name == "partial":
            from functools import partial
            return partial
        raise pickle.UnpicklingError(f"global '{module}.{name}' is forbidden")

def restricted_load(file):
    return RestrictedUnpickler(file).load()
