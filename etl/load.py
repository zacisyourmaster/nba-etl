from datetime import datetime
import pandas as pd
import psycopg2
from psycopg2.extras import RealDictCursor
from sqlalchemy import create_engine
import time
from etl.models import Base


def load_to_postgres(df: pd.DataFrame, db_url: str, table_name="per_game_stats"):
    """Load DataFrame into Postgres."""
    while True:
        try:
            conn = psycopg2.connect(
                dsn=db_url,
                cursor_factory=RealDictCursor,
            )
            # cursor = conn.cursor()
            print("Database connection was Succesfull!")
            conn.close()
            break
        except Exception as e:
            print("Connection Failed")
            print("Error :", e)
            time.sleep(2)
    engine = create_engine(db_url)
    df["scrape_date"] = datetime.now().date()
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    df.to_sql(table_name, engine, if_exists="append", index=False)
