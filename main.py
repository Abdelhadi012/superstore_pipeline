from pathlib import Path
import logging
import pandas as pd
from src.extract import ectract_layer
from src.transform import transform_data
from src.load import load_db

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(name)s| %(message)s")
logger = logging.getLogger(__name__)
project_root = Path(__file__).parent
file_path = (project_root)/"data"/"raw"/"Superstore.csv"

df = ectract_layer(file_path)
df = transform_data(df)
load_db(df)

