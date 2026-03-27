import contextlib
import os
import shlex
from pathlib import Path
from typing import Optional
import shutil
import subprocess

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

    with open("mmseqs.fasta", "w") as out:
        for name, seq in dataset.data.items():
            out.write(f">{name}\n{seq}\n")

    result_folder = Path("mmseqspp_results")
    if result_folder.exists():
        shutil.rmtree(result_folder, ignore_errors=True)
    result_folder.mkdir(parents=True, exist_ok=True)

    cmd_createdb = lambda x: ["mmseqs", "createdb", "../mmseqs.fasta", "seqs.db"] + shlex.split(str(x))
    cmd_prefilter = lambda x: ["mmseqs", "prefilter", "seqs.db", "seqs.db", "seqs.pref", "--threads", str(threads)] + shlex.split(str(prefilter_args)) + shlex.split(str(x))
    cmd_align = lambda x: ["mmseqs", "align", "seqs.db", "seqs.db", "seqs.pref", "seqs.ali", "-e", "inf", "--threads", str(threads)] + shlex.split(str(align_args)) + shlex.split(str(x))
    cmd_convertalis = lambda x: ["mmseqs", "convertalis", "seqs.db", "seqs.db", "seqs.ali", "alis.tsv", "--format-mode", "4", "--format-output", "query,target,fident", "--threads", str(threads)] + shlex.split(str(x))

    LOGGER.info("Start MMseqs2 Align")

    with contextlib.ExitStack() as stack:
        if log_dir is None:
            out = subprocess.DEVNULL
        else:
            out = stack.enter_context(open((Path(log_dir) / f'{dataset.get_name()}_mmseqspp.log').resolve(), "a"))

        subprocess.run(cmd_createdb(""), cwd=result_folder, stdout=out, stderr=out, shell=False)
        subprocess.run(cmd_prefilter(""), cwd=result_folder, stdout=out, stderr=out, shell=False)
        subprocess.run(cmd_align(""), cwd=result_folder, stdout=out, stderr=out, shell=False)
        subprocess.run(cmd_convertalis(""), cwd=result_folder, stdout=out, stderr=out, shell=False)

    if Path("mmseqs.fasta").exists():
        Path("mmseqs.fasta").unlink()

    if not (result_folder / "alis.tsv").is_file():
        raise ValueError("Something went wront with mmseqs alignment. The output file does not exist.")

    df = pd.read_csv(result_folder / "alis.tsv", sep="\t")
    table = df.pivot(index="query", columns="target", values="fident").fillna(0).to_numpy()

    shutil.rmtree(result_folder, ignore_errors=True)

    dataset.cluster_names = dataset.names
    dataset.cluster_map = {n: n for n in dataset.names}
    dataset.cluster_similarity = table
