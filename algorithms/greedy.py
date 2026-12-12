
def greedy(amount, coins):
    """
    Return the change using the largest possible coins first.

    Args:
        amount: The required change in piasters.
        coins: Available coin denominations.

    Returns:
        Dictionary {coin: count} or None if no solution exists.
    """

    if amount < 0:
        return None

    if amount == 0:
        return {}

    # Sort coins from largest to smallest
    coins = sorted(set(coins), reverse=True)

    # Reject invalid coin values
    if any(coin <= 0 for coin in coins):
        raise ValueError("Coins must be positive integers")

    result = {}
    remaining = amount

    for coin in coins:
        count = remaining // coin

        if count > 0:
            result[coin] = count
            remaining %= coin

    # Check if the exact amount was formed
    if remaining != 0:
        return None

    return result


# Test the default coin system
if __name__ == "__main__":

    coins = [25, 50, 100, 500, 1000, 2000]

    amount = 675

    result = greedy(amount, coins)

    print("Amount:", amount)

    if result is None:
        print("No exact change possible")
    else:
        print("Coins used:", result)
        print("Total coins:", sum(result.values()))

    # Counterexample
    print("\n--- Greedy Counterexample ---")

    coins = [25, 75, 100]
    amount = 150

    result = greedy(amount, coins)

    print("Amount:", amount)
    print("Greedy result:", result)
    print("Greedy coin count:", sum(result.values()))
    print("Optimal result: {75: 2}")
    print("Optimal coin count: 2")
