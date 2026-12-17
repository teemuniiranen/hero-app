"""A small roster of heroes, stored in DuckDB."""

import os

import duckdb

DEFAULT_DB = "heroes.duckdb"

_SCHEMA = """
CREATE TABLE IF NOT EXISTS heroes (
    name   VARCHAR PRIMARY KEY,
    city   VARCHAR NOT NULL,
    rating INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5)
)
"""

_SEED = [("teemu", "Helsinki", 5)]

_con: duckdb.DuckDBPyConnection | None = None


def connect(path: str | None = None) -> duckdb.DuckDBPyConnection:
    """Open the roster database and make it the one the functions use.

    The path is `path`, else the HERO_DB environment variable, else
    heroes.duckdb in the working directory. ":memory:" keeps it in memory.
    A new database gets the table and the seed heroes.
    """
    global _con
    close()
    _con = duckdb.connect(path or os.environ.get("HERO_DB", DEFAULT_DB))
    _con.execute(_SCHEMA)
    if _con.execute("SELECT count(*) FROM heroes").fetchone()[0] == 0:
        _con.executemany("INSERT INTO heroes VALUES (?, ?, ?)", _SEED)
    return _con


def close() -> None:
    """Close the roster database, if one is open."""
    global _con
    if _con is not None:
        _con.close()
        _con = None


def _db() -> duckdb.DuckDBPyConnection:
    return _con if _con is not None else connect()


def add_hero(name: str, city: str, rating: int) -> None:
    """Add or update a hero. Ratings go from 1 to 5."""
    if not 1 <= rating <= 5:
        raise ValueError("rating must be between 1 and 5")
    _db().execute(
        "INSERT OR REPLACE INTO heroes VALUES (?, ?, ?)", [name.lower(), city, rating]
    )


def get_hero(name: str) -> dict | None:
    """Return a hero by name, or None if not found."""
    row = _db().execute(
        "SELECT city, rating FROM heroes WHERE name = ?", [name.lower()]
    ).fetchone()
    return {"city": row[0], "rating": row[1]} if row else None


def top_heroes(min_rating: int = 4) -> list[str]:
    """Return the names of heroes rated at least min_rating, sorted."""
    rows = _db().execute(
        "SELECT name FROM heroes WHERE rating >= ? ORDER BY name", [min_rating]
    ).fetchall()
    return [r[0] for r in rows]
