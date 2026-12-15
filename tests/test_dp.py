
import pytest

from algorithms.dp import solve_change_dp


def test_basic_change():
    result = solve_change_dp(75)

    assert result["min_coins"] == 2
    assert sum(result["coins_used"]) == 75
    assert len(result["coins_used"]) == 2


def test_exact_coin():
    result = solve_change_dp(500)

    assert result["min_coins"] == 1
    assert result["coins_used"] == [500]


def test_zero_amount():
    result = solve_change_dp(0)

    assert result["min_coins"] == 0
    assert result["coins_used"] == []


def test_impossible_amount():
    result = solve_change_dp(30)

    assert result["min_coins"] is None
    assert result["coins_used"] == []


def test_greedy_counterexample():
    result = solve_change_dp(6, [1, 3, 4])

    assert result["min_coins"] == 2
    assert sum(result["coins_used"]) == 6
    assert result["coins_used"] == [3, 3]


def test_reconstruction():
    result = solve_change_dp(125)

    assert sum(result["coins_used"]) == 125
    assert len(result["coins_used"]) == result["min_coins"]


def test_duplicate_coins():
    result = solve_change_dp(75, [25, 50, 25])

    assert result["min_coins"] == 2


def test_dp_table():
    result = solve_change_dp(6, [1, 3, 4])

    expected_table = [0, 1, 2, 1, 1, 2, 2]

    assert result["dp_table"] == expected_table


def test_invalid_negative_amount():
    with pytest.raises(ValueError):
        solve_change_dp(-10)


def test_invalid_zero_coin():
    with pytest.raises(ValueError):
        solve_change_dp(50, [25, 0])


def test_invalid_float_amount():
    with pytest.raises(TypeError):
        solve_change_dp(75.5)


def test_invalid_float_coin():
    with pytest.raises(TypeError):
        solve_change_dp(75, [25, 50.5])
