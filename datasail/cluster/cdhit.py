import os
import shlex
import shutil
import subprocess
from pathlib import Path
from typing import Tuple, List, Dict, Optional

import numpy as np

from datasail.cluster.utils import cluster_param_binary_search
from datasail.parsers import MultiYAMLParser
from datasail.reader.utils import DataSet
from datasail.settings import LOGGER, CDHIT, INSTALLED


def run_cdhit(dataset: DataSet, threads: int = 1, log_dir: Optional[Path] = None) -> None:
    """
    Run the CD-HIT tool for protein input.

    Args:
        dataset: DataSet holding all information on the dta to be clustered
        log_dir: Absolute path to the directory to store all the logs in
        threads: number of threads to use for one CD-HIT run
    """
    if not INSTALLED[CDHIT]:
        raise ValueError("CD-HIT is not installed.")

    user_args = MultiYAMLParser(CDHIT).get_user_arguments(dataset.args, ["c", "n"])
    vals = (dataset.args.c, dataset.args.n)  # values to be optimized

    dataset.cluster_names, dataset.cluster_map, dataset.cluster_similarity = cluster_param_binary_search(
        dataset,
        vals,
        (0.4, 2),
        (1, 5),
        user_args,
        threads,
        cdhit_trial,
        lambda x: f"-c {x[0]} -n {x[1]} -l {x[1] - 1}",
        lambda x, y: ((x[0] + y[0]) / 2, c2n((x[0] + y[0]) / 2)),
        log_dir,
    )


def cdhit_trial(
        dataset: DataSet,
        tune_args: Tuple,
        user_args: str,
        threads: int = 1,
        log_file: Optional[Path] = None
) -> Tuple[List[str], Dict[str, str], np.ndarray]:
    """
    Run CD-HIT on the dataset with the given sequence similarity defined by add_args.

    Args:
        dataset: Dataset to run the clustering for
        tune_args: Tune-able arguments that are set by DataSAIL while finding the optimal clustering.
        user_args: Additional arguments specifying the sequence similarity parameter, those can be set by the user
        threads: number of threads to use for one CD-HIT run
        log_file: Filepath to log the output to

    Returns:
        A tuple containing
          - the names of the clusters (cluster representatives)
          - the mapping from cluster members to the cluster names (cluster representatives)
          - the similarity matrix of the clusters (a symmetric matrix filled with 1s)
    """
    results_folder = Path("cdhit_results")

    # Sentinel: Use native pathlib methods for directory creation and removal to mitigate command injection
    shutil.rmtree(results_folder, ignore_errors=True)
    results_folder.mkdir(parents=True, exist_ok=True)

    fasta_file = Path("cdhit.fasta")
    with open(fasta_file, "w") as out:
        for name, seq in dataset.data.items():
            out.write(f">{name}\n{seq}\n")

    # Sentinel: Use subprocess.run with list args to mitigate command injection
    cmd = [
        "cd-hit",
        "-i", str(fasta_file.resolve()),
        "-o", "clusters",
        "-d", "0",
        "-T", str(threads)
    ]
    if isinstance(tune_args, tuple):
        cmd.extend(str(arg) for arg in tune_args)
    else:
        cmd.extend(shlex.split(str(tune_args)))
    cmd.extend(shlex.split(str(user_args)))

    LOGGER.info(shlex.join(cmd))
    print(shlex.join(cmd))

    if log_file is None:
        kwargs = {"stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}
    else:
        log_out = open(log_file.resolve(), "a")
        kwargs = {"stdout": log_out, "stderr": log_out}

    try:
        subprocess.run(cmd, shell=False, cwd=str(results_folder), **kwargs)
    finally:
        if log_file is not None:
            log_out.close()

        # Sentinel: Ensure temporary file is always deleted
        if fasta_file.exists():
            fasta_file.unlink()

    if not (results_folder / "clusters.clstr").is_file():
        shutil.rmtree(results_folder, ignore_errors=True)
        raise ValueError("Something went wrong with cd-hit. The output file does not exist.")

    cluster_map = get_cdhit_map(results_folder / "clusters.clstr")
    cluster_names = list(set(cluster_map.values()))
    cluster_sim = np.ones((len(cluster_names), len(cluster_names)))

    shutil.rmtree(results_folder, ignore_errors=True)

    return cluster_names, cluster_map, cluster_sim


def get_cdhit_map(cluster_file: Path) -> Dict[str, str]:
    """
    Read the cluster assignment from the output of CD-HIT.

    Args:
        cluster_file: filepath of the file that stores the cluster assignment.

    Returns:
        A mapping from entities to cluster representatives
    """
    mapping = {}
    rep = ""
    members = []
    with open(cluster_file, "r") as data:
        for line in data.readlines():
            line = line.strip()
            if line[0] == ">":
                if rep != "":
                    mapping[rep] = rep
                    for name in members:
                        mapping[name] = rep
                rep = ""
                members = []
            elif line[-1] == "*":
                rep = line.split(">")[1].split("...")[0]
            else:
                members.append(line.split(">")[1].split("...")[0])
    mapping[rep] = rep
    for name in members:
        mapping[name] = rep
    return mapping


def c2n(c: float) -> int:
    """
    For an input value for the C-parameter to CD-HIT, return an appropriate value for the parameter n.

    Args:
        c: c parameter to CD-HIT

    Returns:
        An according value for n based on c
    """
    if 0.4 <= c < 0.5:
        return 2
    elif 0.5 <= c < 0.6:
        return 3
    elif 0.6 <= c < 0.7:
        return 4
    else:
        return 5
