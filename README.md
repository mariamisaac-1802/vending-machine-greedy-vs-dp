# Smart Vending Machine

A change-making engine for vending machines at Alexandria University that returns change using **as few coins as possible**, comparing a **Greedy** algorithm with **Dynamic Programming**.

*Course project: Basics of Algorithms*

## Problem

When a student pays more than the price of a snack, the machine must return the change with the minimum number of coins.

- All amounts are integers in **piasters** (100 piasters = 1 EGP).
- Default coin system: `{25, 50, 100, 500, 1000, 2000}`

## Objectives

- Solve the same problem with Greedy and Dynamic Programming.
- Show with a counterexample that Greedy is not always optimal.
- Reconstruct the actual coins from the DP table, not only their number.
- Handle a limited coin stock inside the machine.
- Compare measured running time with theoretical complexity.

## Greedy Counterexample

Greedy is optimal for the default coin system, so a different one is needed to break it.

Coins `{25, 75, 100}`, change `150`:

| Algorithm | Coins returned | Count |
|---|---|---|
| Greedy | 100 + 25 + 25 | 3 |
| Dynamic Programming | 75 + 75 | 2 |

## Project Structure

```
Smart-Vending-Machine/
├── algorithms/
│   ├── greedy.py            # Greedy solution
│   ├── dp.py                # DP solution + reconstruction
│   └── limited_stock.py     # DP with limited coin stock
├── analysis/
│   ├── benchmark.py         # Running time measurement and graph
│   └── complexity.md        # Theoretical vs. experimental analysis
├── visualization/
│   └── visualization.py     # Step-by-step DP table filling
├── tests/
│   └── test_algorithms.py
├── main.py
├── README.md
└── requirements.txt
```

## Function Interface

All algorithms share the same output format so they connect easily in `main.py`:

```python
greedy(amount, coins)          # -> {coin: count} or None
dp(amount, coins)              # -> {coin: count} or None
limited_stock(amount, stock)   # stock = {coin: available} -> {coin: count} or None
```

- Example output: `{75: 2}`
- `amount = 0` returns `{}`.
- `None` means no solution was found. With limited stock, `main.py` prints `exact change only`.

## Expected Complexity

`A` = amount, `n` = number of coin types, `S` = total coins in stock.

| Algorithm | Time | Space | Always optimal? |
|---|---|---|---|
| Greedy | O(n log n) | O(n) | No |
| Dynamic Programming | O(A × n) | O(A) | Yes |
| Limited Stock DP | O(A × S) | O(A × n) | Yes |

Experimental results are documented in `analysis/complexity.md`.

## Getting Started

```bash
pip install -r requirements.txt

python main.py                              # run the engine
python -m analysis.benchmark                # compare running times
python -m visualization.visualization       # show DP table steps
python -m pytest                            # run tests
```

## Team

| Member | Name | Responsibility |
|---|---|---|
| 1 | Habiba | Greedy algorithm and counterexample |
| 2 | Jana | Dynamic Programming and reconstruction |
| 3 | Salma | Limited Stock DP |
| 4 | Mariam | Analysis, benchmark, visualization, integration and testing |
