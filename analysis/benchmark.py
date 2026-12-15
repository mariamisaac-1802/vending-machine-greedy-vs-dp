"""
Benchmark and complexity comparison for the Smart Vending Machine algorithms.

Measures running time experimentally for Greedy, Dynamic Programming, and
Limited Stock DP, compares the results with theoretical complexity, and
generates a comparison graph.
"""

import os
import sys
import time
import matplotlib.pyplot as plt

# Allow running directly as: python analysis/benchmark.py
if __name__ == "__main__" and __package__ is None:
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from algorithms.greedy import greedy
from algorithms.dp import DEFAULT_COINS, solve_change_dp
from algorithms.limited_stock import limited_stock


DEFAULT_AMOUNTS = [500, 1000, 2000, 3000, 4000, 5000]
DEFAULT_STOCK = {coin: 10 for coin in DEFAULT_COINS}


def measure_average_time_ms(func, *args, repeats=5):
    """Run a function multiple times and return average time in milliseconds."""
    start = time.perf_counter()
    for _ in range(repeats):
        func(*args)
    end = time.perf_counter()
    return ((end - start) / repeats) * 1000


def run_benchmark(amounts=None, coins=None, stock=None, repeats=5):
    """
    Measure running times (in ms) for all three algorithms over given amounts.

    Returns:
        Dictionary containing amounts and lists of timings for each algorithm.
    """
    if amounts is None:
        amounts = DEFAULT_AMOUNTS
    if coins is None:
        coins = DEFAULT_COINS
    if stock is None:
        stock = DEFAULT_STOCK

    greedy_times = []
    dp_times = []
    limited_times = []

    for amount in amounts:
        greedy_times.append(measure_average_time_ms(greedy, amount, coins, repeats=repeats))
        dp_times.append(measure_average_time_ms(solve_change_dp, amount, coins, repeats=repeats))
        limited_times.append(
            measure_average_time_ms(limited_stock, amount, stock, repeats=repeats)
        )

    return {
        "amounts": list(amounts),
        "greedy_ms": greedy_times,
        "dp_ms": dp_times,
        "limited_ms": limited_times,
        "coins": list(coins),
        "total_stock": sum(stock.values()),
    }


def print_benchmark_report(results):
    """Print measured running times and compare them with theoretical complexity."""
    amounts = results["amounts"]
    greedy_times = results["greedy_ms"]
    dp_times = results["dp_ms"]
    limited_times = results["limited_ms"]

    print("=" * 68)
    print("Smart Vending Machine - Running Time Benchmark")
    print("=" * 68)
    print(f"Coins (n = {len(results['coins'])}): {results['coins']}")
    print(f"Limited stock total coins (S = {results['total_stock']})")
    print("-" * 68)
    print(f"{'Amount (A)':<12} {'Greedy (ms)':<16} {'DP (ms)':<16} {'Limited DP (ms)':<16}")
    print("-" * 68)

    for i in range(len(amounts)):
        print(
            f"{amounts[i]:<12} "
            f"{greedy_times[i]:<16.4f} "
            f"{dp_times[i]:<16.4f} "
            f"{limited_times[i]:<16.4f}"
        )

    print("=" * 68)
    print("\nExperimental Results vs. Theoretical Complexity:")
    print("- Greedy [O(n log n)]:")
    print("    Does NOT depend on amount A, so its time stays nearly flat.")
    print("- Standard DP [O(A * n)]:")
    print("    Depends linearly on amount A, so doubling A roughly doubles time.")
    print("- Limited Stock DP [O(A * S)]:")
    print("    Depends on amount A and total stock S, so it is the slowest,")
    print("    but handles finite coin quantities accurately.")


def plot_benchmark(results, save_path="analysis/benchmark_graph.png", show_plot=True):
    """Plot a line graph comparing the running times of the three algorithms."""
    amounts = results["amounts"]

    plt.figure(figsize=(9, 5))
    plt.plot(amounts, results["greedy_ms"], marker="o", label="Greedy - O(n log n)")
    plt.plot(amounts, results["dp_ms"], marker="s", label="Dynamic Programming - O(A * n)")
    plt.plot(amounts, results["limited_ms"], marker="^", label="Limited Stock DP - O(A * S)")

    plt.title("Running Time Comparison: Greedy vs. DP vs. Limited Stock DP")
    plt.xlabel("Change Amount A (piasters)")
    plt.ylabel("Average Running Time (ms)")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()

    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=150)
        print(f"\nGraph saved to: {save_path}")

    if show_plot:
        plt.show()
    else:
        plt.close()


if __name__ == "__main__":
    benchmark_results = run_benchmark()
    print_benchmark_report(benchmark_results)
    plot_benchmark(benchmark_results, show_plot=True)
