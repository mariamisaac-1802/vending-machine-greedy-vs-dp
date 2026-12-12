
# Greedy Algorithm

## 1. Overview

The Greedy Algorithm is used to solve the Change-Making Problem.

It tries to return the required amount using the largest possible coin at each step.

The goal is to minimize the total number of coins.

## 2. Default Coin System

The default coins are:

```python
[25, 50, 100, 500, 1000, 2000]
```

All amounts are in piasters.

## 3. How It Works

1. Sort coins in descending order.
2. Start with the largest coin.
3. Divide the remaining amount by the coin value.
4. Add the maximum possible number of that coin.
5. Update the remaining amount.
6. Continue until all coins are checked.
7. If the remaining amount is not zero, return None.

## 4. Example

Input:

```python
amount = 675
coins = [25, 50, 100, 500, 1000, 2000]
```

Output:

```python
{500: 1, 100: 1, 50: 1, 25: 1}
```

Total coins: 4

## 5. Counterexample

Greedy does not always give the optimal solution.

Input:

```python
amount = 150
coins = [25, 75, 100]
```

Greedy Result:

```python
{100: 1, 25: 2}
```

Total: 3 coins

Optimal Result:

```python
{75: 2}
```

Total: 2 coins

This proves that Greedy is not always optimal.

## 6. Time and Space Complexity

Let n be the number of coin types.

- Time Complexity: O(n log n)
- Space Complexity: O(n)

Sorting takes O(n log n), and checking all coins takes O(n).

## 7. Function Interface

```python
greedy(amount, coins)
```

Return values:

- Dictionary: If exact change is possible.
- `{}`: If the amount is zero.
- `None`: If exact change is impossible.

## 8. How to Run

From the project root:

```bash
python -m algorithms.greedy
```

Or import the function:

```python
from algorithms.greedy import greedy

result = greedy(675, [25, 50, 100, 500, 1000, 2000])

print(result)
```
