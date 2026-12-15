"""
Smart Vending Machine - Main Program

Integrates Greedy, Dynamic Programming, Limited Stock DP,
DP Table Visualization, and Running Time Benchmarking.
"""

from algorithms.greedy import greedy
from algorithms.dp import DEFAULT_COINS, solve_change_dp
from algorithms.limited_stock import limited_stock
from analysis.benchmark import plot_benchmark, print_benchmark_report, run_benchmark
from analysis.complexity import print_theoretical_complexity
from visualization.visualization import visualize_dp


DEFAULT_MACHINE_STOCK = {
    25: 10,
    50: 10,
    100: 10,
    500: 5,
    1000: 5,
    2000: 5,
}


def coins_list_to_dict(coins_list):
    """Convert a list like [75, 75] into a dictionary like {75: 2}."""
    counts = {}
    for coin in coins_list:
        counts[coin] = counts.get(coin, 0) + 1
    return dict(sorted(counts.items(), reverse=True))


def compare_algorithms(amount, coins=None, stock=None):
    """
    Run Greedy, DP, and (optionally) Limited Stock DP for the same amount.

    Returns:
        Dictionary with results and coin counts for each algorithm.
    """
    if coins is None:
        coins = DEFAULT_COINS

    greedy_result = greedy(amount, coins)
    dp_raw = solve_change_dp(amount, coins)
    dp_result = coins_list_to_dict(dp_raw["coins_used"]) if dp_raw["min_coins"] is not None else None

    limited_result = limited_stock(amount, stock) if stock is not None else None

    return {
        "amount": amount,
        "coins": list(coins),
        "greedy": greedy_result,
        "greedy_count": sum(greedy_result.values()) if greedy_result is not None else None,
        "dp": dp_result,
        "dp_count": dp_raw["min_coins"],
        "limited": limited_result,
        "limited_count": sum(limited_result.values()) if limited_result is not None else None,
    }


def display_comparison(amount, coins=None, stock=None):
    """Print a clear side-by-side comparison for a change amount."""
    summary = compare_algorithms(amount, coins=coins, stock=stock)

    print(f"\nChange Amount: {summary['amount']} piasters")
    print(f"Coin System:   {summary['coins']}")
    print("-" * 50)

    if summary["greedy"] is None:
        print("Greedy:           No exact change possible")
    else:
        print(f"Greedy:           {summary['greedy']} (total: {summary['greedy_count']} coins)")

    if summary["dp"] is None:
        print("DP (Optimal):     No exact change possible")
    else:
        print(f"DP (Optimal):     {summary['dp']} (total: {summary['dp_count']} coins)")

    if stock is not None:
        if summary["limited"] is None:
            print("Limited Stock DP: Exact change only (cannot make change with current stock)")
        else:
            print(
                f"Limited Stock DP: {summary['limited']} (total: {summary['limited_count']} coins)"
            )

    if (
        summary["greedy_count"] is not None
        and summary["dp_count"] is not None
        and summary["greedy_count"] > summary["dp_count"]
    ):
        print(
            f"--> Greedy used {summary['greedy_count']} coins, "
            f"while DP found a better solution with {summary['dp_count']} coins!"
        )
    elif summary["greedy"] is None and summary["dp"] is not None:
        print("--> Greedy failed to find change, while DP succeeded!")


def show_counterexample():
    """Demonstrate a case where Greedy is NOT optimal."""
    print("\n=== Greedy Counterexample ===")
    print("Suppose the machine uses coins {25, 75, 100} and needs 150 piasters:")
    display_comparison(amount=150, coins=[25, 75, 100])


def run_vending_machine_demo():
    """Handle one snack purchase in the vending machine."""
    try:
        price = int(input("Enter snack price in piasters (e.g. 325): "))
        paid = int(input("Enter amount paid in piasters (e.g. 500): "))
    except ValueError:
        print("Please enter valid whole numbers.")
        return

    if price < 0 or paid < 0:
        print("Amounts cannot be negative.")
        return

    if paid < price:
        print("Not enough money paid!")
        return

    change = paid - price
    print(f"\nReturning change for {paid} - {price} = {change} piasters:")
    display_comparison(change, coins=DEFAULT_COINS, stock=DEFAULT_MACHINE_STOCK)


def main():
    """Run the interactive Smart Vending Machine menu."""
    while True:
        print("\n" + "=" * 50)
        print("   Smart Vending Machine (Alexandria University)")
        print("=" * 50)
        print("1. Calculate change for a snack purchase")
        print("2. Show Greedy counterexample")
        print("3. Visualize DP table step by step")
        print("4. Run benchmark, complexity comparison & graph")
        print("0. Exit")

        choice = input("Choose an option (0-4): ").strip()

        if choice == "1":
            run_vending_machine_demo()
        elif choice == "2":
            show_counterexample()
        elif choice == "3":
            visualize_dp(amount=6, coins=[1, 3, 4])
        elif choice == "4":
            print_theoretical_complexity()
            results = run_benchmark()
            print_benchmark_report(results)
            plot_benchmark(results, show_plot=True)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 0, 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
