from urllib.parse import quote_plus

password = quote_plus("Chvchvb3vr3@#!")
# Configuration
DATABASE_URI = f"postgresql://postgres:{password}@localhost/nba_db"
