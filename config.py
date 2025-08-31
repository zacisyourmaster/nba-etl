import os
from dotenv import load_dotenv
from urllib.parse import quote_plus

load_dotenv()

password = quote_plus(os.getenv("POSTGRES_PASSWORD", ""))
username = quote_plus(os.getenv("POSTGRES_USERNAME", ""))
DATABASE_URL = f"postgresql://{username}:{password}@localhost/nba_db"
