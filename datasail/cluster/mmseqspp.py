import os
from pathlib import Path
from typing import Optional
import shutil
import subprocess
import shlex
import contextlib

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

    LOGGER.info("Start MMseqs2 Align")

    with contextlib.ExitStack() as stack:
        if log_dir is None:
            out_file = subprocess.DEVNULL
        else:
            log_file = (Path(log_dir) / f'{dataset.get_name()}_mmseqspp.log').resolve()
            out_file = stack.enter_context(open(log_file, "a"))

        createdb_cmd = ["mmseqs", "createdb", "../mmseqs.fasta", "seqs.db"]
        subprocess.run(createdb_cmd, stdout=out_file, stderr=subprocess.STDOUT, cwd=str(result_folder), check=True)

        prefilter_cmd = ["mmseqs", "prefilter", "seqs.db", "seqs.db", "seqs.pref", "--threads", str(threads)]
        if prefilter_args:
            prefilter_cmd.extend(shlex.split(prefilter_args))
        subprocess.run(prefilter_cmd, stdout=out_file, stderr=subprocess.STDOUT, cwd=str(result_folder), check=True)

        align_cmd = ["mmseqs", "align", "seqs.db", "seqs.db", "seqs.pref", "seqs.ali", "-e", "inf", "--threads", str(threads)]
        if align_args:
            align_cmd.extend(shlex.split(align_args))
        subprocess.run(align_cmd, stdout=out_file, stderr=subprocess.STDOUT, cwd=str(result_folder), check=True)

        convertalis_cmd = ["mmseqs", "convertalis", "seqs.db", "seqs.db", "seqs.ali", "alis.tsv", "--format-mode", "4", "--format-output", "query,target,fident", "--threads", str(threads)]
        subprocess.run(convertalis_cmd, stdout=out_file, stderr=subprocess.STDOUT, cwd=str(result_folder), check=True)

    os.remove("mmseqs.fasta")

    if not (result_folder / "alis.tsv").is_file():
        raise ValueError("Something went wront with mmseqs alignment. The output file does not exist.")

    df = pd.read_csv(result_folder / "alis.tsv", sep="\t")
    table = df.pivot(index="query", columns="target", values="fident").fillna(0).to_numpy()

    shutil.rmtree(result_folder, ignore_errors=True)

    dataset.cluster_names = dataset.names
    dataset.cluster_map = {n: n for n in dataset.names}
    dataset.cluster_similarity = table
