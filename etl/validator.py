import pandas as pd


def validate_no_negative_stats(df: pd.DataFrame):
    numeric_cols = ["points", "rebounds", "assists", ...]
    assert (df[numeric_cols] >= 0).all().all(), "Negative values found!"


# def validate_unique_game_entries(df: pd.DataFrame):
#     assert df.duplicated(subset=["player_id", "game_date"]).sum() == 0, (
#         "Duplicate game entries exist!"
#     )


def validate_minutes(df: pd.DataFrame):
    assert (df["minutes"] <= 48).all(), "Minutes exceed 48!"


def validate(df: pd.DataFrame) -> bool:
    validate_no_negative_stats(df)
    # validate_unique_game_entries(df)
    validate_minutes(df)
    return True
