import os
from pathlib import Path
import pandas as pd
import logging

logger = logging.getLogger(__name__)

def ectract_layer(file_path: str | Path) -> pd.dataframe:
    logger.info("Start Extract layer on (%s)", file_path)

    if not file_path.exists():
        logger.info("Path:(%s) is not exists. ", file_path)
        raise FileNotFoundError()
    if not file_path.is_file():
        print(f"File in:({file_path}), not not exist.")
        raise IsADirectoryError()
    if file_path.stat().st_size == 0:
        print(f"File:({file_path}), is empty")
        raise ValueError()
    df = pd.read_csv(file_path)
    logger.info("Finshed extract layer, read (%d) rows from (%s)", len(df), file_path)

    return df

