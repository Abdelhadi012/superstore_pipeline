import pandas as pd
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

# List of column to validate and convert 
required_columns = ['row_id', 'order_id', 'order_date', 'ship_date', 'product_id', 'sales', 'profit']
date_column = ['order_date', 'ship_date']
numric_column = ['sales', 'profit', 'discount', 'quantity']

# Make all the columns name snake_case
def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        df.columns = df.columns.str.strip().str.lower().str.replace(r"\s+", "_", regex=True)
        return df 

# Check if there any required columns is missing
def validate_column(df: pd.DataFrame, required_columns) -> None:
    missings = [column for column in required_columns if column not in df.columns]
    if missings:
        raise ValueError(f"There are required columns missing: {missings}")

# Clean the text columns if there is any space befor of after
def clean_string(df: pd.DataFrame):
    df = df.copy()
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].str.strip()
    return df

# Convert numric columns and date time to there valid type of data
def fix_type(df: pd.DataFrame, date_column, numric_column) -> pd.DataFrame:
    df = df.copy()
    df[numric_column] = df[numric_column].apply(pd.to_numeric, errors='coerce')
    df[date_column] = df[date_column].apply(pd.to_datetime,format="%d-%m-%Y" ,errors='coerce')
    return df

# Removing dublicate and bad rows
def remove_bad_rows(df: pd.DataFrame, required_columns):
    df = df.copy()
    before = len(df)
    df = df.drop_duplicates()
    df = df.dropna(subset=required_columns)
    df = df[(df['sales'] >= 0) & (df['ship_date'] >= df['order_date'])]
    logger.info("%d have been removed", before - len(df))
    return df


def transform_data(df: pd.DataFrame):
    logger.info("Start transforming.")
    df = normalize_columns(df)
    validate_column(df, required_columns)
    df = clean_string(df)
    df = fix_type(df, date_column, numric_column)
    df = remove_bad_rows(df, required_columns)

    logger.info("Transform layer finshed succsefully.")
    return df

    