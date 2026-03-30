import pytest
from mytestlibrary import round_robin_survivor, track_time


def test_round_robin_basic():
    players = list(range(1, 8))
    assert round_robin_survivor(players, 3) == 4


def test_round_robin_step_two():
    players = list(range(1, 11))
    assert round_robin_survivor(players, 2) == 5


def test_round_robin_invalid_step():
    with pytest.raises(ValueError):
        round_robin_survivor([1, 2, 3], 0)


def test_round_robin_empty_players():
    with pytest.raises(ValueError):
        round_robin_survivor([], 3)


def test_track_time_decorator(capsys):
    @track_time
    def multiply(a, b):
        return a * b

    result = multiply(6, 7)
    captured = capsys.readouterr()
    assert result == 42
    assert "took" in captured.out
