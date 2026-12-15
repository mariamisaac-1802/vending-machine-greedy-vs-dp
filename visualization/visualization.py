"""
Step-by-step visualization of filling the Dynamic Programming (DP) table
for a small amount in the Smart Vending Machine project.
"""


def _format_cell(value):
    """Format a DP table cell for clean printing."""
    if value is None:
        return "inf"
    return str(value)


def _print_table(dp_table, last_coin):
    """Print the current DP table and last_coin array as aligned rows."""
    amounts = range(len(dp_table))

    index_row = "  Amount   | " + " ".join(f"{a:>4}" for a in amounts)
    dp_row = "  MinCoins | " + " ".join(f"{_format_cell(v):>4}" for v in dp_table)
    coin_row = "  LastCoin | " + " ".join(
        f"{(c if c is not None else '-'):>4}" for c in last_coin
    )

    print(index_row)
    print("  " + "-" * (len(index_row) - 2))
    print(dp_row)
    print(coin_row)


def visualize_dp(amount=6, coins=None, show_steps=True):
    """
    Fill the DP table for a small amount and print each step clearly.

    Args:
        amount: Target change amount (recommended small integer, e.g. 6).
        coins: List of coin denominations (defaults to [1, 3, 4]).
        show_steps: If True, print every update and the table at each step.

    Returns:
        Dictionary with min_coins, coins_used, dp_table, and last_coin.
    """
    if coins is None:
        coins = [1, 3, 4]

    if amount < 0:
        raise ValueError("Amount cannot be negative.")

    coins = sorted(set(coins))
    inf = amount + 1

    dp_table = [inf] * (amount + 1)
    last_coin = [None] * (amount + 1)
    dp_table[0] = 0

    if show_steps:
        print("=" * 60)
        print("DP Table Step-by-Step Visualization")
        print(f"Target amount: {amount} | Coins: {coins}")
        print("=" * 60)
        print("\nInitial Table (dp[0] = 0, others = inf):")
        _print_table(
            [v if v != inf else None for v in dp_table],
            last_coin,
        )

    for current_amount in range(1, amount + 1):
        if show_steps:
            print(f"\n--- Step {current_amount}: Finding best coins for amount = {current_amount} ---")

        for coin in coins:
            if coin <= current_amount:
                remaining = current_amount - coin
                if dp_table[remaining] == inf:
                    if show_steps:
                        print(
                            f"  Try coin {coin}: dp[{remaining}] is inf (cannot reach {remaining})"
                        )
                    continue

                candidate = dp_table[remaining] + 1
                if candidate < dp_table[current_amount]:
                    dp_table[current_amount] = candidate
                    last_coin[current_amount] = coin
                    if show_steps:
                        print(
                            f"  Try coin {coin}: dp[{remaining}] + 1 = {candidate} -> UPDATED!"
                        )
                else:
                    if show_steps:
                        print(
                            f"  Try coin {coin}: dp[{remaining}] + 1 = {candidate} (keep {dp_table[current_amount]})"
                        )

        if show_steps:
            _print_table(
                [v if v != inf else None for v in dp_table],
                last_coin,
            )

    # Reconstruct the actual coins used
    coins_used = []
    if dp_table[amount] != inf:
        remaining = amount
        if show_steps:
            print("\n" + "=" * 60)
            print("Reconstructing the Optimal Solution:")

        while remaining > 0:
            coin = last_coin[remaining]
            coins_used.append(coin)
            if show_steps:
                print(
                    f"  At amount {remaining}: pick coin {coin} -> remaining = {remaining - coin}"
                )
            remaining -= coin

    min_coins = None if dp_table[amount] == inf else dp_table[amount]
    readable_table = [v if v != inf else None for v in dp_table]

    if show_steps:
        print("\nFinal Result:")
        if min_coins is None:
            print(f"  No exact change possible for {amount}.")
        else:
            print(f"  Minimum coins needed: {min_coins}")
            print(f"  Coins used: {coins_used}")
        print("=" * 60)

    return {
        "amount": amount,
        "min_coins": min_coins,
        "coins_used": coins_used,
        "dp_table": readable_table,
        "last_coin": last_coin,
    }


if __name__ == "__main__":
    # Small counterexample where Greedy fails (1+4+1 = 3 coins) vs DP (3+3 = 2 coins)
    visualize_dp(amount=6, coins=[1, 3, 4])
