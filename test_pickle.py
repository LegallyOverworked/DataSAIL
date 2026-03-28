import pickle
from datasail.reader.utils import DataSet
from datasail.reader.safe_unpickler import SafeUnpickler
import numpy as np

ds = DataSet(type="protein", format="fasta", data={"A": "MALL"})
ds.similarity = np.array([[1, 0], [0, 1]])

with open("test.pkl", "wb") as f:
    pickle.dump(ds, f)

with open("test.pkl", "rb") as f:
    ds2 = SafeUnpickler.load_safe(f)

print(ds2.data)
print(ds2.similarity)
