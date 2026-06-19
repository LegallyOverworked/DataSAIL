import os
import shlex
import shutil
import subprocess
from pathlib import Path
from typing import Optional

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

    fasta_file = Path("mmseqs.fasta").resolve()
    with open(fasta_file, "w") as out:
        for name, seq in dataset.data.items():
            out.write(f">{name}\n{seq}\n")

    result_folder = Path("mmseqspp_results").resolve()
    if result_folder.exists():
        shutil.rmtree(result_folder, ignore_errors=True)
    result_folder.mkdir(parents=True, exist_ok=True)

    log_out = None
    if log_dir is not None:
        log_file = (Path(log_dir) / f"{dataset.get_name()}_mmseqspp.log").resolve()
        log_out = open(log_file, "a")
    else:
        log_out = subprocess.DEVNULL

    try:
        # Sentinel: Use subprocess.run with list args to mitigate command injection
        cmds = [
            ["mmseqs", "createdb", str(fasta_file), "seqs.db"],
            ["mmseqs", "prefilter", "seqs.db", "seqs.db", "seqs.pref", "--threads", str(threads)],
            ["mmseqs", "align", "seqs.db", "seqs.db", "seqs.pref", "seqs.ali", "-e", "inf", "--threads", str(threads)],
            ["mmseqs", "convertalis", "seqs.db", "seqs.db", "seqs.ali", "alis.tsv", "--format-mode", "4", "--format-output", "query,target,fident", "--threads", str(threads)]
        ]

        if prefilter_args:
            cmds[1].extend(shlex.split(str(prefilter_args)))
        if align_args:
            cmds[2].extend(shlex.split(str(align_args)))

        LOGGER.info("Start MMseqs2 Align")
        for cmd in cmds:
            LOGGER.info(shlex.join(cmd))
            proc = subprocess.run(cmd, cwd=str(result_folder), stdout=log_out, stderr=subprocess.STDOUT, shell=False)
            if proc.returncode != 0:
                raise RuntimeError(f"MMseqs2 command failed: {shlex.join(cmd)}")
    finally:
        if log_dir is not None:
            log_out.close()
        if fasta_file.exists():
            fasta_file.unlink()

    if not (result_folder / "alis.tsv").is_file():
        shutil.rmtree(result_folder, ignore_errors=True)
        raise ValueError("Something went wrong with mmseqs alignment. The output file does not exist.")

    df = pd.read_csv(result_folder / "alis.tsv", sep="\t")
    table = df.pivot(index="query", columns="target", values="fident").fillna(0).to_numpy()

    shutil.rmtree(result_folder, ignore_errors=True)

    dataset.cluster_names = dataset.names
    dataset.cluster_map = {n: n for n in dataset.names}
    dataset.cluster_similarity = table
