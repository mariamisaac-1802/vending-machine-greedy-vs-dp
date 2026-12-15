
def limited_stock(amount, stock):
    """
    Find the minimum number of coins needed to make the given amount
    without exceeding the available stock of each coin.

    Args:
        amount: The target amount in piasters.
        stock: Dictionary {coin: available_quantity}.

    Returns:
        Dictionary {coin: used_quantity} if a solution exists.
        {} if amount is zero.
        None if no exact solution exists.
    """
    # Validate the amount.
    if type(amount) is not int:
        raise TypeError("Amount must be an integer.")

    # Validate the stock dictionary.
    if not isinstance(stock, dict):
        raise TypeError("Stock must be a dictionary.")

    # Validate coin denominations and stock quantities.
    for coin, count in stock.items():

        if type(coin) is not int:
            raise TypeError("Coin denominations must be integers.")

        if type(count) is not int:
            raise TypeError("Stock quantities must be integers.")

        if coin <= 0 or count < 0:
            raise ValueError(
                "Coins must be positive and stock cannot be negative."
            )

    if amount < 0:
        return None

    if amount == 0:
        return {}

    coins = sorted(stock.items())

    n = len(coins)
    INF = float("inf")

    # DP[i][a] = minimum coins needed to make amount a
    # using the first i coin types.
    dp = [[INF] * (amount + 1) for _ in range(n + 1)]

    # Store how many coins of each type were selected.
    choice = [[0] * (amount + 1) for _ in range(n + 1)]

    # Base case: zero coins are needed to make amount zero.
    for i in range(n + 1):
        dp[i][0] = 0

    # Fill the DP table.
    for i in range(1, n + 1):

        coin, available = coins[i - 1]

        for a in range(1, amount + 1):

            max_coins = min(available, a // coin)

            for k in range(max_coins + 1):

                remaining = a - (k * coin)

                if dp[i - 1][remaining] != INF:

                    current = dp[i - 1][remaining] + k

                    if current < dp[i][a]:
                        dp[i][a] = current
                        choice[i][a] = k

    # No exact solution exists.
    if dp[n][amount] == INF:
        return None

    # Reconstruct the actual coins used.
    result = {}
    remaining = amount

    for i in range(n, 0, -1):

        coin = coins[i - 1][0]
        used = choice[i][remaining]

        if used > 0:
            result[coin] = used

        remaining -= used * coin

    return result