import os
import shutil
import shlex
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

    with open("mmseqs.fasta", "w") as out:
        for name, seq in dataset.data.items():
            out.write(f">{name}\n{seq}\n")

    result_folder = Path("mmseqspp_results")
    if result_folder.exists():
        shutil.rmtree(result_folder, ignore_errors=True)
    result_folder.mkdir(parents=True, exist_ok=True)

    log_out = subprocess.DEVNULL if log_dir is None else open((Path(log_dir) / f'{dataset.get_name()}_mmseqspp.log').resolve(), "a")

    try:
        # Sentinel: Use subprocess.run with list args to mitigate command injection
        cmd_createdb = ["mmseqs", "createdb", "../mmseqs.fasta", "seqs.db"]
        LOGGER.info("Start MMseqs2 Align")
        LOGGER.info(shlex.join(cmd_createdb))
        subprocess.run(cmd_createdb, cwd=str(result_folder), stdout=log_out, stderr=log_out, shell=False, check=True)

        cmd_prefilter = ["mmseqs", "prefilter", "seqs.db", "seqs.db", "seqs.pref", "--threads", str(threads)]
        if prefilter_args:
            cmd_prefilter.extend(shlex.split(str(prefilter_args)))
        LOGGER.info(shlex.join(cmd_prefilter))
        subprocess.run(cmd_prefilter, cwd=str(result_folder), stdout=log_out, stderr=log_out, shell=False, check=True)

        cmd_align = ["mmseqs", "align", "seqs.db", "seqs.db", "seqs.pref", "seqs.ali", "-e", "inf", "--threads", str(threads)]
        if align_args:
            cmd_align.extend(shlex.split(str(align_args)))
        LOGGER.info(shlex.join(cmd_align))
        subprocess.run(cmd_align, cwd=str(result_folder), stdout=log_out, stderr=log_out, shell=False, check=True)

        cmd_convert = ["mmseqs", "convertalis", "seqs.db", "seqs.db", "seqs.ali", "alis.tsv", "--format-mode", "4", "--format-output", "query,target,fident", "--threads", str(threads)]
        LOGGER.info(shlex.join(cmd_convert))
        subprocess.run(cmd_convert, cwd=str(result_folder), stdout=log_out, stderr=log_out, shell=False, check=True)
    except subprocess.CalledProcessError as e:
        LOGGER.error(f"MMseqs2 failed with code {e.returncode}")
    finally:
        if log_out is not subprocess.DEVNULL:
            log_out.close()
        fasta_path = Path("mmseqs.fasta")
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
