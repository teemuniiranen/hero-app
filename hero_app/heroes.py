"""A small in-memory roster of heroes."""

HEROES: dict[str, dict] = {
    "teemu": {"city": "Helsinki", "rating": 5},
    "captain helsinki": {"city": "Helsinki", "rating": 5},
}


def add_hero(name: str, city: str, rating: int) -> None:
    """Add or update a hero. Ratings go from 1 to 5."""
    if not 1 <= rating <= 5:
        raise ValueError("rating must be between 1 and 5")
    HEROES[name.lower()] = {"city": city, "rating": rating}


def get_hero(name: str) -> dict | None:
    """Return a hero by name, or None if not found."""
    return HEROES.get(name.lower())


def top_heroes(min_rating: int = 4) -> list[str]:
    """Return the names of heroes rated at least min_rating, sorted."""
    return sorted(n for n, h in HEROES.items() if h["rating"] >= min_rating)
