import pickle
import io

class SafeUnpickler(pickle.Unpickler):
    SAFE_CLASSES = {
        ('builtins', 'set'),
        ('builtins', 'dict'),
        ('builtins', 'list'),
        ('builtins', 'str'),
        ('builtins', 'int'),
        ('builtins', 'bytes'),
        ('builtins', 'float'),
        ('builtins', 'tuple'),
        ('builtins', 'frozenset'),
        ('builtins', 'bytearray'),
        ('numpy.core.multiarray', '_reconstruct'),
        ('numpy.core.multiarray', 'scalar'),
        ('numpy._core.multiarray', '_reconstruct'),
        ('numpy._core.multiarray', 'scalar'),
        ('numpy', 'ndarray'),
        ('numpy', 'dtype'),
        ('numpy.core.numeric', '_frombuffer'),
        ('datasail.reader.utils', 'DataSet'),
    }

    def find_class(self, module, name):
        if (module, name) in self.SAFE_CLASSES:
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"Unpickling of {module}.{name} is forbidden for security reasons")

    @classmethod
    def load_safe(cls, file):
        return cls(file).load()
