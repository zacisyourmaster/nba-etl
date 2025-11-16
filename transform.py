import pandas as pd
import numpy as np
from bs4 import BeautifulSoup
from io import StringIO


def parse_html_to_dataframe(html_file: str, year: int) -> pd.DataFrame:
    """Transform raw HTML into a cleaned pandas DataFrame."""
    with open(html_file, encoding="utf-8") as f:
        page = f.read()

    soup = BeautifulSoup(page, "html.parser")
    soup.find("tr", class_="thead").decompose()  # type: ignore
    player_table = soup.find(id="per_game_stats")
    df = pd.read_html(StringIO(str(player_table)))[0]
    df["Year"] = year
    return df


def map_csv_columns_to_db(df: pd.DataFrame) -> pd.DataFrame:
    column_mapping = {
        "Player": "player",
        "Pos": "position",
        "Age": "age",
        "Team": "team",
        "G": "games",
        "GS": "games_started",
        "MP": "minutes_played",
        "FG": "field_goals",
        "FGA": "field_goals_attempted",
        "FG%": "fg_pct",
        "3P": "three_pointers",
        "3PA": "three_pointers_attempted",
        "3P%": "three_pt_pct",
        "2P": "two_pointers",
        "2PA": "two_pointers_attempted",
        "2P%": "two_pt_pct",
        "eFG%": "efg_pct",
        "FT": "free_throws",
        "FTA": "free_throws_attempted",
        "FT%": "ft_pct",
        "ORB": "off_rebounds",
        "DRB": "def_rebounds",
        "TRB": "total_rebounds",
        "AST": "assists",
        "STL": "steals",
        "BLK": "blocks",
        "TOV": "turnovers",
        "PF": "personal_fouls",
        "PTS": "points",
        "Year": "year",
    }

    # Rename columns
    df = df.rename(columns=column_mapping)

    # Select only the columns that exist in both CSV and database schema
    db_columns = list(column_mapping.values())
    existing_columns = [col for col in db_columns if col in df.columns]

    return df[existing_columns]


def add_advanced_metrics(df: pd.DataFrame) -> pd.DataFrame:
    mp = df["minutes_played"].replace(0, np.nan)
    fga = df["field_goals_attempted"].replace(0, np.nan)
    fta = df["free_throws_attempted"].replace(0, np.nan)

    # -------------------------
    # 1. Per-36 Stats
    # -------------------------
    per36_stats = [
        ("points", "points_per_36"),
        ("assists", "assists_per_36"),
        ("total_rebounds", "rebounds_per_36"),
        ("steals", "steals_per_36"),
        ("blocks", "blocks_per_36"),
        ("turnovers", "turnovers_per_36"),
    ]

    for raw_col, new_col in per36_stats:
        df[new_col] = (df[raw_col] / mp) * 36

    # -------------------------
    # 2. Shooting Efficiency
    # -------------------------

    # True Shooting %
    df["ts_pct"] = df["points"] / (2 * (fga + 0.44 * fta))

    # Free Throw Rate (FTr)
    df["ftr"] = df["free_throws_attempted"] / fga

    # 3PA Rate
    df["three_pta_rate"] = df["three_pointers_attempted"] / fga

    # -------------------------
    # 3. Rate-Based Stats
    # -------------------------
    df["reb_rate"] = df["total_rebounds"] / mp
    df["ast_rate"] = df["assists"] / mp
    df["stl_rate"] = df["steals"] / mp
    df["blk_rate"] = df["blocks"] / mp

    # -------------------------
    # 4. Assist-to-Turnover Ratio
    # -------------------------
    df["ast_to_ratio"] = df["assists"] / df["turnovers"].replace(0, np.nan)

    # -------------------------
    # 5. Simple Usage Rate
    # -------------------------
    df["usage_simple"] = (
        df["field_goals_attempted"]
        + 0.44 * df["free_throws_attempted"]
        + df["turnovers"]
    ) / mp

    # Optional: Fill NaN created by safe division
    df = df.fillna(0)

    return df


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Apply cleaning rules (drop, normalize, combine players)."""
    df = df.drop(columns=["Rk", "Awards", "Unnamed: 0"], errors="ignore")
    df["Player"] = (
        df["Player"].str.replace("*", "", regex=False).str.replace(".", "", regex=False)
    )
    df["Team"] = df["Team"].str.replace(r"\d*TM", "TOT", regex=True)
    df = df[df["Player"] != "League Average"]

    def combine_players(g):
        if g.shape[0] == 1:
            return g
        row = g[g["Team"] == "TOT"].copy()
        row["Team"] = g.iloc[-1, :]["Team"]
        return row

    df = df.groupby("Player", group_keys=False).apply(combine_players)  # type: ignore
    df[["FG%", "3P%", "eFG%", "FT%"]] = df[["FG%", "3P%", "eFG%", "FT%"]].fillna(0)

    # Convert numeric columns
    numeric_cols = df.columns.drop(["Player", "Pos", "Team"])
    df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors="coerce")
    # df = map_csv_columns_to_db(df)
    # df = add_advanced_metrics(df)
    return df
