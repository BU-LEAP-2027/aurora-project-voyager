from parts.distance import distance


def test_distance_has_commas():
    assert "25,955,436,203 km" in distance(25955436203)
