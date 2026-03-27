import contextlib
import os
import shlex
import shutil
import subprocess
from pathlib import Path
from typing import Optional

import numpy as np

from datasail.parsers import MultiYAMLParser
from datasail.reader.utils import DataSet
from datasail.settings import LOGGER, INSTALLED, MASH


def run_mash(dataset: DataSet, threads: int = 1, log_dir: Optional[Path] = None) -> None:
    """
    Run MASH on the provided dataset.

    Args:
        dataset: Dataset to run MASH for
        threads: number of threads to use for one CD-HIT run
        log_dir: Filepath to store the output of MASH to
    """
    if not INSTALLED[MASH]:
        raise ValueError("MASH is not installed.")
    parser = MultiYAMLParser(MASH)
    sketch_args = parser.get_user_arguments(dataset.args, [], 0)
    dist_args = parser.get_user_arguments(dataset.args, [], 1)

    results_folder = Path("mash_results")

    tmp = Path("tmp")
    tmp.mkdir(parents=True, exist_ok=True)
    for name, filepath in dataset.data.items():
        shutil.copy(filepath, tmp)

    if results_folder.exists():
        shutil.rmtree(results_folder, ignore_errors=True)
    results_folder.mkdir(parents=True, exist_ok=True)

    # Use Path.resolve() because mash will be run inside results_folder
    tmp_path = tmp.resolve()

    # We want to match all .fna files, so we expand the glob in python instead of bash
    import glob
    fna_files = glob.glob(str(tmp_path / "*.fna"))

    cmd_sketch = ["mash", "sketch", "-p", str(threads), "-o", "./cluster"] + fna_files + shlex.split(str(sketch_args))
    cmd_dist = ["mash", "dist", "-p", str(threads)] + shlex.split(str(dist_args)) + ["-t", "cluster.msh", "cluster.msh"]

    LOGGER.info("Start MASH clustering")

    with contextlib.ExitStack() as stack:
        if log_dir is None:
            out = subprocess.DEVNULL
        else:
            out = stack.enter_context(open((log_dir / f'{dataset.get_name()}_mash.log').resolve(), "w"))

        subprocess.run(cmd_sketch, cwd=results_folder, stdout=out, stderr=out, shell=False)

        with open(results_folder / "cluster.tsv", "w") as tsv_out:
            subprocess.run(cmd_dist, cwd=results_folder, stdout=tsv_out, stderr=out, shell=False)

    shutil.rmtree(tmp, ignore_errors=True)

    if not (results_folder / "cluster.tsv").exists():
        raise ValueError("Something went wrong with MASH. The output file does not exist.")

    dataset.cluster_map = dict((n, n) for n in dataset.names)
    dataset.cluster_distance = read_mash_tsv(results_folder / "cluster.tsv", len(dataset.names))
    dataset.cluster_names = dataset.names

    shutil.rmtree(results_folder, ignore_errors=True)
    shutil.rmtree(tmp, ignore_errors=True)


def read_mash_tsv(filename: Path, num_entities: int) -> np.ndarray:
    """
    Read in the TSV file with pairwise distances produces by MASH.

    Args:
        filename: Filename of the file to read from
        num_entities: Number of entities in the set

    Returns:
        Symmetric 2D-numpy array storing pairwise distances
    """
    output = np.zeros((num_entities, num_entities))
    with open(filename, "r") as data:
        for i, line in enumerate(data.readlines()[1:]):
            for j, val in enumerate(line.strip().split("\t")[1:]):
                output[i, j] = float(val)
    return output
