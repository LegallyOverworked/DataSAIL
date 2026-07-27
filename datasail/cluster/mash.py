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
    if results_folder.exists():
        shutil.rmtree(results_folder, ignore_errors=True)
    results_folder.mkdir(parents=True, exist_ok=True)

    tmp = Path("tmp")
    tmp.mkdir(parents=True, exist_ok=True)
    for name, filepath in dataset.data.items():
        shutil.copy(filepath, tmp)

    LOGGER.info("Start MASH clustering")

    # Sentinel: Use subprocess.run with list args to mitigate command injection
    fna_files = [str(f.resolve()) for f in tmp.glob("*.fna")]

    cmd_sketch = ["mash", "sketch", "-p", str(threads), "-o", "./cluster"] + fna_files
    if sketch_args:
        cmd_sketch += shlex.split(str(sketch_args))

    cmd_dist = ["mash", "dist", "-p", str(threads)]
    if dist_args:
        cmd_dist += shlex.split(str(dist_args))
    cmd_dist += ["-t", "cluster.msh", "cluster.msh"]

    log_out = subprocess.DEVNULL
    log_err = subprocess.DEVNULL
    if log_dir is not None:
        log_out = open((log_dir / f"{dataset.get_name()}_mash.log").resolve(), "w")
        log_err = log_out

    LOGGER.info(shlex.join(cmd_sketch))
    result_sketch = subprocess.run(cmd_sketch, cwd=results_folder, stdout=log_out, stderr=log_err, shell=False)

    result_dist = None
    if result_sketch.returncode == 0:
        LOGGER.info(shlex.join(cmd_dist))
        with open(results_folder / "cluster.tsv", "w") as tsv_out:
            result_dist = subprocess.run(cmd_dist, cwd=results_folder, stdout=tsv_out, stderr=log_err, shell=False)

    if log_dir is not None:
        log_out.close()

    shutil.rmtree(tmp, ignore_errors=True)

    if not (results_folder / "cluster.tsv").exists() or result_sketch.returncode != 0 or result_dist is None or result_dist.returncode != 0:
        raise ValueError("Something went wrong with MASH. The output file does not exist.")

    dataset.cluster_map = dict((n, n) for n in dataset.names)
    dataset.cluster_distance = read_mash_tsv(results_folder / "cluster.tsv", len(dataset.names))
    dataset.cluster_names = dataset.names

    shutil.rmtree(results_folder, ignore_errors=True)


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
