import contextlib
import os
import re
import shlex
import shutil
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
    if result_folder.exists():
        shutil.rmtree(result_folder, ignore_errors=True)
    result_folder.mkdir(parents=True, exist_ok=True)

    cmd_makedb = lambda x: ["diamond", "makedb", "--in", "../diamond.fasta", "--db", "seqs.dmnd"] + shlex.split(str(makedb_args)) + shlex.split(str(x)) + ["--threads", str(threads)]
    cmd_blastp = lambda x: ["diamond", "blastp", "--db", "seqs.dmnd", "--query", "../diamond.fasta", "--out", "alis.tsv", "--outfmt", "6", "qseqid", "sseqid", "pident", "--threads", str(threads)] + shlex.split(str(blastp_args)) + shlex.split(str(x))

    LOGGER.info("Start DIAMOND")

    with contextlib.ExitStack() as stack:
        if log_dir is None:
            out = subprocess.DEVNULL
        else:
            out = stack.enter_context(open((Path(log_dir) / f'{dataset.get_name()}_mmseqspp.log').resolve(), "a"))

        subprocess.run(cmd_makedb(""), cwd=result_folder, stdout=out, stderr=out, shell=False)
        subprocess.run(cmd_blastp(""), cwd=result_folder, stdout=out, stderr=out, shell=False)

    if Path("diamond.fasta").exists():
        Path("diamond.fasta").unlink()

    if not (result_folder / "alis.tsv").is_file():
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
