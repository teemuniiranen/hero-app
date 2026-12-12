import pytest

from hero_app.heroes import HEROES, add_hero, get_hero, top_heroes


@pytest.fixture(autouse=True)
def reset_roster():
    saved = dict(HEROES)
    yield
    HEROES.clear()
    HEROES.update(saved)


def test_add_and_get_hero():
    add_hero("Aino", "Kuopio", 4)
    assert get_hero("aino") == {"city": "Kuopio", "rating": 4}


def test_rating_out_of_range():
    with pytest.raises(ValueError):
        add_hero("Bad", "Nowhere", 6)


def test_top_heroes_includes_min_rating():
    add_hero("Aino", "Kuopio", 4)
    assert "aino" in top_heroes(4)
