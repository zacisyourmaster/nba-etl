import pandas as pd
from sqlalchemy import create_engine

from models import Base


def load_to_postgres(df: pd.DataFrame, db_url: str, table_name="per_game_stats"):
    """Load DataFrame into Postgres."""
    engine = create_engine(db_url)
    Base.metadata.create_all(engine)
    df.to_sql(table_name, engine, if_exists="append", index=False)
