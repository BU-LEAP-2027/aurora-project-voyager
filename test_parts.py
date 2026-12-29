from address import read_address
from parts.distance import distance


def test_distance_has_commas():
    assert "25,955,436,203 km" in distance(25955436203)


def test_address_with_birthday():
    assert read_address({"birthday": "2004-05-17"}) == {"birth_date": "2004-05-17"}


def test_strange_address_gives_no_birthday():
    assert read_address({"birthday": "yesterday"}) == {"birth_date": None}
