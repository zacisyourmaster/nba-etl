from sqlalchemy import Column, Integer, Float, String
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


class PlayerStats(Base):
    __tablename__ = "per_game_stats"

    id = Column(Integer, primary_key=True, autoincrement=True)
    player = Column(String)
    position = Column(String)
    age = Column(Integer)
    team = Column(String)
    games = Column(Integer)
    games_started = Column(Integer)
    minutes_played = Column(Float)
    field_goals = Column(Float)
    field_goals_attempted = Column(Float)
    fg_pct = Column(Float)
    three_pointers = Column(Float)
    three_pointers_attempted = Column(Float)
    three_pt_pct = Column(Float)
    two_pointers = Column(Float)
    two_pointers_attempted = Column(Float)
    two_pt_pct = Column(Float)
    efg_pct = Column(Float)
    free_throws = Column(Float)
    free_throws_attempted = Column(Float)
    ft_pct = Column(Float)
    off_rebounds = Column(Float)
    def_rebounds = Column(Float)
    total_rebounds = Column(Float)
    assists = Column(Float)
    steals = Column(Float)
    blocks = Column(Float)
    turnovers = Column(Float)
    personal_fouls = Column(Float)
    points = Column(Float)
    year = Column(Integer)
