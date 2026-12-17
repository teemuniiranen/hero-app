import pytest

from hero_app import heroes
from hero_app.heroes import add_hero, get_hero, top_heroes


@pytest.fixture(autouse=True)
def roster():
    heroes.connect(":memory:")
    yield
    heroes.close()


def test_add_and_get_hero():
    add_hero("Aino", "Kuopio", 4)
    assert get_hero("aino") == {"city": "Kuopio", "rating": 4}


def test_rating_out_of_range():
    with pytest.raises(ValueError):
        add_hero("Bad", "Nowhere", 6)


def test_top_heroes_includes_min_rating():
    add_hero("Aino", "Kuopio", 4)
    assert "aino" in top_heroes(4)


def test_new_database_is_seeded():
    assert get_hero("teemu") == {"city": "Helsinki", "rating": 5}


def test_update_replaces_hero():
    add_hero("Aino", "Kuopio", 4)
    add_hero("aino", "Lahti", 3)
    assert get_hero("Aino") == {"city": "Lahti", "rating": 3}


def test_roster_persists_in_file(tmp_path):
    db = str(tmp_path / "heroes.duckdb")
    heroes.connect(db)
    add_hero("Aino", "Kuopio", 4)
    heroes.close()
    heroes.connect(db)
    assert get_hero("aino") == {"city": "Kuopio", "rating": 4}
