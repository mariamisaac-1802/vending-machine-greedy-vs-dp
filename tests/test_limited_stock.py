
import pytest

from algorithms.limited_stock import limited_stock


def test_zero_amount():
    assert limited_stock(0, {25: 2}) == {}


def test_negative_amount():
    assert limited_stock(-10, {25: 2}) is None


def test_exact_change_with_one_coin():
    assert limited_stock(100, {25: 2, 50: 1, 100: 1}) == {100: 1}


def test_minimum_number_of_coins():
    assert limited_stock(150, {25: 2, 50: 2, 100: 1}) == {
        50: 1,
        100: 1
    }


def test_respects_available_stock():
    assert limited_stock(100, {25: 1}) is None


def test_no_exact_solution():
    assert limited_stock(150, {25: 1, 50: 1}) is None


def test_zero_stock_is_allowed():
    assert limited_stock(75, {25: 3, 50: 0}) == {25: 3}


def test_empty_stock():
    assert limited_stock(50, {}) is None


@pytest.mark.parametrize("stock", [
    {25: -1},
    {0: 3},
    {-5: 2},
])
def test_invalid_stock_raises_value_error(stock):
    with pytest.raises(ValueError):
        limited_stock(100, stock)


def test_finds_better_solution_than_greedy():
    assert limited_stock(6, {1: 4, 3: 2, 4: 1}) == {3: 2}


@pytest.mark.parametrize("amount", [
    10.5,
    "100",
    True,
])
def test_invalid_amount_raises_type_error(amount):
    with pytest.raises(TypeError):
        limited_stock(amount, {25: 2})


@pytest.mark.parametrize("stock", [
    [25, 50],
    "invalid",
    None,
])
def test_invalid_stock_type_raises_type_error(stock):
    with pytest.raises(TypeError):
        limited_stock(100, stock)


@pytest.mark.parametrize("stock", [
    {25.5: 2},
    {"25": 2},
])
def test_invalid_coin_type_raises_type_error(stock):
    with pytest.raises(TypeError):
        limited_stock(100, stock)


@pytest.mark.parametrize("stock", [
    {25: 2.5},
    {25: "2"},
    {25: True},
])
def test_invalid_stock_count_raises_type_error(stock):
    with pytest.raises(TypeError):
        limited_stock(100, stock)
