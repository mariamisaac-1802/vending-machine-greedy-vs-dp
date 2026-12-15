# Dynamic Programming (DP) – Minimum Coin Change

## 1. Overview

This module implements the **Dynamic Programming solution** for the Minimum Coin Change problem in the Smart Vending Machine project.

The goal is to find the minimum number of coins needed to represent a given amount of money using the available coin denominations.

Unlike the Greedy algorithm, which makes a locally optimal choice at every step, Dynamic Programming considers previously solved subproblems to guarantee an optimal solution when a solution exists.

The implementation also reconstructs the actual coins used, not just the minimum number of coins.

---

## 2. Currency System

The project uses Egyptian currency, represented in **piasters**.

- 100 piasters = 1 EGP
- Default coin denominations:

```python
DEFAULT_COINS = [25, 50, 100, 500, 1000, 2000]
```

All amounts and coin values are represented as integers in piasters.

For example:
- 1 EGP = 100 piasters
- 5 EGP = 500 piasters
- 20 EGP = 2000 piasters

Using integer values avoids floating-point precision problems.

---

## 3. Function Description

The main function is:

```python
solve_change_dp(amount, coins=DEFAULT_COINS)
```

### Parameters

| Parameter | Description |
|---|---|
| `amount` | The amount of money to represent, in piasters. |
| `coins` | Available coin denominations. Defaults to `DEFAULT_COINS`. |

The function returns a dictionary containing:

| Key | Description |
|---|---|
| `amount` | The requested amount. |
| `min_coins` | Minimum number of coins required. |
| `coins_used` | Actual coins selected to make the amount. |
| `dp_table` | Minimum coin counts calculated for every amount from 0 to the target. |
| `last_coin` | The last coin selected for each amount, used for reconstruction. |

If the amount cannot be represented using the available denominations, `min_coins` is `None` and `coins_used` is an empty list.

---

## 4. How Dynamic Programming Works

The implementation uses **Bottom-Up Dynamic Programming**, also known as Tabulation.

Instead of solving the original problem directly, we solve smaller amounts first and use their results to calculate larger amounts.

### Step 1: Define the DP State

We define:

```python
dp_table[x]
```

As the minimum number of coins needed to represent amount `x`.

For example:

- `dp_table[0] = 0`: No coins are needed to make zero.
- `dp_table[25] = 1`: One 25-piaster coin is needed.
- `dp_table[50] = 1`: One 50-piaster coin is needed.

### Step 2: Initialize the DP Table

```python
dp_table = [amount + 1] * (amount + 1)
last_coin = [None] * (amount + 1)

dp_table[0] = 0
```

**Why do we initialize the table with `amount + 1`?**

The maximum possible number of coins for a positive integer amount, using positive integer denominations, cannot exceed the amount itself.

Therefore, `amount + 1` is used as an initial value representing an unreachable amount (effectively infinity).

We then set `dp_table[0] = 0` because zero coins are required to make zero.

The `last_coin` array stores which coin was selected to reach each amount. It will help us reconstruct the solution later.

### Step 3: Calculate the Minimum Number of Coins

```python
for current_amount in range(1, amount + 1):

    for coin_value in coins:

        if coin_value <= current_amount:

            remaining_amount = current_amount - coin_value

            possible_coin_count = dp_table[remaining_amount] + 1

            if possible_coin_count < dp_table[current_amount]:

                dp_table[current_amount] = possible_coin_count
                last_coin[current_amount] = coin_value
```

For every amount, we try every coin denomination that does not exceed the current amount.

The idea is:

1. Choose a possible coin.
2. Subtract its value from the current amount.
3. Look up the minimum number of coins needed for the remaining amount.
4. Add one for the coin we just selected.
5. Keep the option that gives the smallest coin count.

### Step 4: The DP Recurrence Relation

The mathematical recurrence is:

\[
DP[x] = \min_{c \leq x}(DP[x-c] + 1)
\]

Where:

- `x` is the current amount.
- `c` is a coin denomination.
- `DP[x-c]` is the minimum number of coins needed for the remaining amount.
- `+1` represents the coin we just selected.

The base case is:

\[
DP[0] = 0
\]

This recurrence builds the optimal solution from previously calculated smaller solutions.

---

## 5. Example: Making 75 Piasters

Using the default denominations:

```python
coins = [25, 50, 100, 500, 1000, 2000]
amount = 75
```

The optimal solution is:

```text
50 + 25 = 75
```

Therefore:

```text
Minimum coins = 2
Coins used = [50, 25]
```

A simplified view of the DP table:

| Amount | Minimum Coins |
|---:|---:|
| 0 | 0 |
| 25 | 1 |
| 50 | 1 |
| 75 | 2 |

The algorithm calculates these values in increasing order, so the smaller amounts are already solved when they are needed.

---

## 6. Why Dynamic Programming Can Be Better Than Greedy

Greedy chooses the largest coin that does not exceed the remaining amount.

This does not always produce the optimal answer for every possible coin system.

Consider this example:

```python
amount = 6
coins = [1, 3, 4]
```

**Greedy solution:**

```text
4 + 1 + 1 = 6
```

Number of coins = 3.

**Dynamic Programming solution:**

```text
3 + 3 = 6
```

Number of coins = 2.

DP finds the optimal solution because it compares all valid previous subproblems instead of committing to the largest coin first.

Note: This is a demonstration using custom denominations, not the project's default Egyptian coin system.

---

## 7. Reconstructing the Actual Coins

Finding the minimum number of coins is not enough for this project. We also need to know which coins were selected.

This is why the implementation uses:

```python
last_coin = [None] * (amount + 1)
```

Whenever a better solution is found, we store the selected coin:

```python
last_coin[current_amount] = coin_value
```

After calculating the DP table, we reconstruct the solution:

```python
coins_used = []
remaining_amount = amount

while remaining_amount > 0:

    selected_coin = last_coin[remaining_amount]

    coins_used.append(selected_coin)

    remaining_amount -= selected_coin
```

### How reconstruction works

For an amount of 75:

1. Look at `last_coin[75]` and retrieve the selected coin.
2. Subtract that coin from 75.
3. Look up the selected coin for the remaining amount.
4. Repeat until the remaining amount becomes zero.

The result is the actual list of coins that produces the optimal amount.

This reconstruction takes O(number of selected coins) time.

---

## 8. Handling Special Cases and Invalid Inputs

The function validates its inputs before running the algorithm.

| Case | Expected Behavior |
|---|---|
| Amount is zero | Returns 0 minimum coins and an empty coin list. |
| Amount is negative | Raises `ValueError`. |
| Amount is a float | Raises `TypeError`. |
| Coin denomination is zero or negative | Raises `ValueError`. |
| Coin denomination is a float | Raises `TypeError`. |
| Duplicate denominations | Removes duplicates automatically. |
| Amount cannot be represented | Returns `min_coins = None` and an empty coin list. |
| Coins are provided as a string | Raises `TypeError`. |

For example, with the default denominations:

```python
result = solve_change_dp(30)
```

No combination of the available coins can make 30 piasters.

The function returns:

```python
{
    "amount": 30,
    "min_coins": None,
    "coins_used": [],
    ...
}
```

This makes it possible for the vending machine to recognize when exact change cannot be provided.

---

## 9. Time and Space Complexity

Let:

- `A` = requested amount.
- `N` = number of available coin denominations.

### Time Complexity

The algorithm uses two nested loops:

- The outer loop iterates from 1 to `A`.
- The inner loop checks all `N` coin denominations.

Therefore:

\[
\boxed{O(A \times N)}
\]

The reconstruction process takes at most O(A) additional time because every selected coin has a positive integer value.

The overall time complexity remains:

\[
\boxed{O(A \times N)}
\]

### Space Complexity

The implementation stores:

- `dp_table`: A + 1 elements.
- `last_coin`: A + 1 elements.
- `coins_used`: At most A elements.

Therefore:

\[
\boxed{O(A)}
\]

The DP algorithm uses more memory than a simple Greedy implementation, but it guarantees an optimal result for the unbounded coin-change problem.

---

## 10. Important DP Notes

1. **Bottom-Up Approach:** The algorithm solves smaller amounts first and builds toward the target amount.

2. **Optimal Substructure:** An optimal solution for an amount can be constructed using optimal solutions for smaller amounts.

3. **Overlapping Subproblems:** The same smaller amounts are needed repeatedly. Storing their results in the DP table avoids recalculating them.

4. **Unbounded Coin Change:** The algorithm assumes an unlimited supply of each denomination. It does not check the available physical stock of coins.

5. **Order of Processing:** Amounts are processed in increasing order, ensuring that the required smaller amounts have already been calculated.

6. **Optimality:** The algorithm finds the minimum number of coins whenever the amount is representable using the supplied denominations.

7. **Coin Reconstruction:** The `last_coin` array allows the algorithm to return the actual optimal combination, not just the minimum count.

8. **DP vs. Limited Stock DP:** This implementation does not consider inventory limits. The Limited Stock algorithm is responsible for handling finite coin quantities.

9. **Currency Representation:** All calculations use integer piasters rather than floating-point EGP values.

---

## 11. How to Run

From the root directory of the project:

```powershell
python -m algorithms.dp
```

To run the DP tests:

```powershell
python -m pytest tests/test_dp.py -v
```

Example output for the built-in test:

```text
Amount: 75
Minimum coins: 2
Coins used: [50, 25]
```

---

## 12. Conclusion

The Dynamic Programming implementation provides an optimal solution to the Minimum Coin Change problem.

It uses a Bottom-Up approach to calculate the minimum number of coins, stores intermediate results in a DP table, and uses a separate array to reconstruct the actual coins selected.

Its time complexity is O(A × N), and its space complexity is O(A).

This implementation is designed for the unlimited-coin version of the Smart Vending Machine problem. Inventory restrictions are handled separately by the Limited Stock DP implementation.