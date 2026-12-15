"""
Integration and comparison tests for all Smart Vending Machine modules.
"""

import pytest

from algorithms.dp import DEFAULT_COINS, solve_change_dp
from algorithms.greedy import greedy
from algorithms.limited_stock import limited_stock
from analysis.benchmark import plot_benchmark, run_benchmark
from main import coins_list_to_dict, compare_algorithms
from visualization.visualization import visualize_dp


def test_greedy_default_coins():
    result = greedy(675, DEFAULT_COINS)
    assert result == {500: 1, 100: 1, 50: 1, 25: 1}
    assert sum(result.values()) == 4


def test_greedy_edge_cases():
    assert greedy(0, DEFAULT_COINS) == {}
    assert greedy(-50, DEFAULT_COINS) is None
    assert greedy(30, DEFAULT_COINS) is None

    with pytest.raises(ValueError):
        greedy(100, [25, 0])


@pytest.mark.parametrize("amount", [0, 25, 75, 150, 675, 1325])
def test_greedy_matches_dp_on_default_coins(amount):
    greedy_res = greedy(amount, DEFAULT_COINS)
    dp_res = solve_change_dp(amount, DEFAULT_COINS)

    assert greedy_res is not None
    assert sum(greedy_res.values()) == dp_res["min_coins"]


def test_counterexample_dp_beats_greedy():
    # Coins {25, 75, 100}, amount 150 -> Greedy: 100+25+25 (3), DP: 75+75 (2)
    greedy_res = greedy(150, [25, 75, 100])
    dp_res = solve_change_dp(150, [25, 75, 100])

    assert sum(greedy_res.values()) == 3
    assert dp_res["min_coins"] == 2
    assert dp_res["coins_used"] == [75, 75]


def test_greedy_fails_where_dp_succeeds():
    # Coins {2, 5}, amount 6 -> Greedy picks 5 and gets stuck; DP finds 2+2+2
    assert greedy(6, [2, 5]) is None
    dp_res = solve_change_dp(6, [2, 5])
    assert dp_res["min_coins"] == 3
    assert dp_res["coins_used"] == [2, 2, 2]


def test_main_helpers_and_limited_stock():
    assert coins_list_to_dict([75, 75]) == {75: 2}

    summary = compare_algorithms(150, coins=[25, 75, 100], stock={25: 1, 75: 2, 100: 1})
    assert summary["greedy_count"] == 3
    assert summary["dp"] == {75: 2}
    assert summary["dp_count"] == 2
    assert summary["limited"] == {75: 2}

    no_stock = compare_algorithms(150, coins=[25, 75, 100], stock={25: 1, 75: 1})
    assert no_stock["limited"] is None


def test_visualization_small_amount():
    result = visualize_dp(amount=6, coins=[1, 3, 4], show_steps=False)
    assert result["min_coins"] == 2
    assert result["coins_used"] == [3, 3]
    assert result["dp_table"] == [0, 1, 2, 1, 1, 2, 2]


def test_benchmark_and_plot(tmp_path):
    results = run_benchmark(
        amounts=[50, 100],
        coins=[25, 50, 100],
        stock={25: 4, 50: 4, 100: 4},
        repeats=2,
    )
    assert len(results["greedy_ms"]) == 2
    assert len(results["dp_ms"]) == 2
    assert len(results["limited_ms"]) == 2
    assert all(t >= 0 for t in results["dp_ms"])

    graph_file = tmp_path / "test_graph.png"
    plot_benchmark(results, save_path=str(graph_file), show_plot=False)
    assert graph_file.exists()
    assert graph_file.stat().st_size > 0
