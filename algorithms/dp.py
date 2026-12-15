
DEFAULT_COINS = [25, 50, 100, 500, 1000, 2000]


def solve_change_dp(amount, coins=DEFAULT_COINS):

    if isinstance(amount, bool) or not isinstance(amount, int):
        raise TypeError("Amount must be an integer.")

    if amount < 0:
        raise ValueError("Amount cannot be negative.")

    if isinstance(coins, (str, bytes)):
        raise TypeError("Coins must be an iterable of integers.")

    try:
        coins = list(coins)
    except TypeError:
        raise TypeError("Coins must be an iterable of integers.")

    for coin_value in coins:
        if isinstance(coin_value, bool) or not isinstance(coin_value, int):
            raise TypeError("Coin denominations must be integers.")
        if coin_value <= 0:
            raise ValueError("Coin denominations must be positive.")

    coins = sorted(set(coins))

    # dp_table[amount] = minimum coins needed for that amount
    dp_table = [amount + 1] * (amount + 1)

    # Stores the last coin used to reach each amount
    last_coin = [None] * (amount + 1)

    dp_table[0] = 0

    for current_amount in range(1, amount + 1):

        for coin_value in coins:

            if coin_value <= current_amount:

                remaining_amount = current_amount - coin_value

                possible_coin_count = dp_table[remaining_amount] + 1

                if possible_coin_count < dp_table[current_amount]:

                    dp_table[current_amount] = possible_coin_count
                    last_coin[current_amount] = coin_value

    if dp_table[amount] == amount + 1:
        return {
            "amount": amount,
            "min_coins": None,
            "coins_used": [],
            "dp_table": [
                value if value != amount + 1 else None
                for value in dp_table
            ],
            "last_coin": last_coin
        }

    # Reconstruct the actual coins used
    coins_used = []
    remaining_amount = amount

    while remaining_amount > 0:

        selected_coin = last_coin[remaining_amount]

        coins_used.append(selected_coin)

        remaining_amount -= selected_coin

    return {
        "amount": amount,
        "min_coins": dp_table[amount],
        "coins_used": coins_used,
        "dp_table": [
            value if value != amount + 1 else None
            for value in dp_table
        ],
        "last_coin": last_coin
    }


if __name__ == "__main__":

    result = solve_change_dp(400)

    print("Amount:", result["amount"])
    print("Minimum coins:", result["min_coins"])
    print("Coins used:", result["coins_used"])
