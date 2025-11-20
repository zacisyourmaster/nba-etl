from datetime import datetime

from extract import fetch_html
from transform import (
    parse_html_to_dataframe,
    clean_dataframe,
    map_csv_columns_to_db,
    add_advanced_metrics,
)
from load import load_to_postgres
from validator import validate
from config import DATABASE_URL
import argparse

def run_pipeline():
    parser=argparse.ArgumentParser()
    parser.add_argument("--no_save")
    year = datetime.now().year+1
    html_file = f"data/raw_html/{year}.html"

    # Extract
    fetch_html(year, html_file)

    # Transform
    df = parse_html_to_dataframe(html_file, year)
    df = clean_dataframe(df)
    df = map_csv_columns_to_db(df)
    clean = add_advanced_metrics(df)
    assert validate(clean)
    # Load
    load_to_postgres(clean, DATABASE_URL)


if __name__ == "__main__":
    run_pipeline()
