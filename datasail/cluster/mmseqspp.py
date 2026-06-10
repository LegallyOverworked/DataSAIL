import os
import shlex
import subprocess
from pathlib import Path
from typing import Optional
import shutil

import pandas as pd

from datasail.parsers import MultiYAMLParser
from datasail.reader.utils import DataSet
from datasail.settings import LOGGER, MMSEQS2, INSTALLED, MMSEQSPP


def run_mmseqspp(dataset: DataSet, threads: int, log_dir: Optional[Path] = None) -> None:
    """
    Run MMseqs2 on a dataset in clustering mode.

    Args:
        dataset: Dataset to be clustered.
        threads: Number of threads to be used by the clustering algorithm.
        log_dir: Directory to store the logs.
    """
    if not INSTALLED[MMSEQS2]:
        raise ValueError("MMseqs is not installed.")

    parser = MultiYAMLParser(MMSEQSPP)
    prefilter_args = parser.get_user_arguments(dataset.args, [], 0)
    align_args = parser.get_user_arguments(dataset.args, [], 1)

    fasta_path = Path("mmseqs.fasta")

    with open(fasta_path, "w") as out:
        for name, seq in dataset.data.items():
            out.write(f">{name}\n{seq}\n")

    result_folder = Path("mmseqspp_results")
    if result_folder.exists():
        shutil.rmtree(result_folder, ignore_errors=True)
    result_folder.mkdir(parents=True, exist_ok=True)

    # Sentinel: Use subprocess.run with list args sequentially to mitigate command injection
    cmds = [
        ["mmseqs", "createdb", str(fasta_path.resolve()), "seqs.db"],
        ["mmseqs", "prefilter", "seqs.db", "seqs.db", "seqs.pref", "--threads", str(threads)] + shlex.split(str(prefilter_args)),
        ["mmseqs", "align", "seqs.db", "seqs.db", "seqs.pref", "seqs.ali", "-e", "inf", "--threads", str(threads)] + shlex.split(str(align_args)),
        ["mmseqs", "convertalis", "seqs.db", "seqs.db", "seqs.ali", "alis.tsv", "--format-mode", "4", "--format-output", "query,target,fident", "--threads", str(threads)]
    ]

    LOGGER.info("Start MMseqs2 Align")

    log_file = (Path(log_dir) / f"{dataset.get_name()}_mmseqspp.log").resolve() if log_dir else Path(os.devnull)

    with open(log_file, "a" if log_dir else "w") as f:
        for cmd in cmds:
            LOGGER.info(shlex.join(cmd))
            proc = subprocess.run(cmd, cwd=str(result_folder), stdout=f, stderr=f, shell=False)
            if proc.returncode != 0:
                break

    if fasta_path.exists():
        fasta_path.unlink()

    if not (result_folder / "alis.tsv").is_file():
        raise ValueError("Something went wront with mmseqs alignment. The output file does not exist.")

    df = pd.read_csv(result_folder / "alis.tsv", sep="\t")
    table = df.pivot(index="query", columns="target", values="fident").fillna(0).to_numpy()

    shutil.rmtree(result_folder, ignore_errors=True)

    dataset.cluster_names = dataset.names
    dataset.cluster_map = {n: n for n in dataset.names}
    dataset.cluster_similarity = table
