import os
import re
import shutil
import shlex
import subprocess
from pathlib import Path
from typing import Optional

import pandas as pd

from datasail.parsers import MultiYAMLParser
from datasail.reader.utils import DataSet
from datasail.settings import INSTALLED, MMSEQS2, DIAMOND, LOGGER


def run_diamond(dataset: DataSet, threads: int = 1, log_dir: Optional[Path] = None) -> None:
    """
    Run Diamond on a dataset in clustering mode.

    Args:
        dataset: Dataset to be clustered.
        threads: Number of threads to be used by the clustering algorithm.
        log_dir: Directory to store the logs.
    """
    if not INSTALLED[MMSEQS2]:
        raise ValueError("MMseqs is not installed.")

    parser = MultiYAMLParser(DIAMOND)
    makedb_args = parser.get_user_arguments(dataset.args, [], 0)
    blastp_args = parser.get_user_arguments(dataset.args, [], 1)

    with open("diamond.fasta", "w") as out:
        for name, seq in dataset.data.items():
            seq = re.sub(r'[^ACDEFGHIKLMNPQRSTVWY]', 'G', seq)
            out.write(f">{name}\n{seq}\n")

    result_folder = Path("diamond_results")

    # Sentinel: Use subprocess.run with list args to mitigate command injection
    shutil.rmtree(result_folder, ignore_errors=True)
    result_folder.mkdir(parents=True, exist_ok=True)

    def parse_args(args):
        if isinstance(args, tuple):
            return [str(a) for a in args]
        return shlex.split(str(args))

    makedb_args_list = parse_args(makedb_args)
    blastp_args_list = parse_args(blastp_args)

    cmd1 = ["diamond", "makedb", "--in", "../diamond.fasta", "--db", "seqs.dmnd"] + makedb_args_list + ["--threads", str(threads)]
    cmd2 = ["diamond", "blastp", "--db", "seqs.dmnd", "--query", "../diamond.fasta", "--out", "alis.tsv", "--outfmt", "6", "qseqid", "sseqid", "pident", "--threads", str(threads)] + blastp_args_list

    LOGGER.info("Start DIAMOND")
    LOGGER.info(f"Command 1: {shlex.join(cmd1)}")
    LOGGER.info(f"Command 2: {shlex.join(cmd2)}")

    if log_dir is None:
        proc1 = subprocess.run(cmd1, cwd=str(result_folder), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, shell=False)
        if proc1.returncode == 0:
            proc2 = subprocess.run(cmd2, cwd=str(result_folder), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, shell=False)
    else:
        with open((Path(log_dir) / f'{dataset.get_name()}_mmseqspp.log').resolve(), 'a') as out:
            proc1 = subprocess.run(cmd1, cwd=str(result_folder), stdout=out, stderr=subprocess.STDOUT, shell=False)
            if proc1.returncode == 0:
                proc2 = subprocess.run(cmd2, cwd=str(result_folder), stdout=out, stderr=subprocess.STDOUT, shell=False)

    Path("diamond.fasta").unlink(missing_ok=True)

    if not (result_folder / "alis.tsv").is_file():
        shutil.rmtree(result_folder, ignore_errors=True)
        raise ValueError("Something went wrong with DIAMOND alignment. The output file does not exist.")

    df = pd.read_csv(result_folder / "alis.tsv", sep="\t")
    df.columns = ["query", "target", "pident"]
    df["fident"] = df["pident"] / 100
    rev = df.copy(deep=True)
    rev.columns = ["target", "query", "pident", "fident"]
    df = pd.concat([df, rev])
    df = df.groupby(["query", "target"]).agg({"fident": "mean"}).reset_index()
    table = df.pivot(index="query", columns="target", values="fident").fillna(0)

    shutil.rmtree(result_folder, ignore_errors=True)

    dataset.cluster_names = table.index.tolist()
    dataset.cluster_map = {n: n for n in dataset.cluster_names}
    dataset.cluster_similarity = table.to_numpy()
