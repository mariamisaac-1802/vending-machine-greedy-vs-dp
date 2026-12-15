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
- Visualize how the DP table is filled step by step for a small amount.
- Measure running time experimentally, plot a comparison graph, and compare with theoretical complexity.

## Greedy Counterexample

Greedy is optimal for the default coin system, so a different one is needed to break it.

Coins `{25, 75, 100}`, change `150`:

| Algorithm | Coins returned | Count |
|---|---|---|
| Greedy | 100 + 25 + 25 | 3 |
| Dynamic Programming | 75 + 75 | 2 |

## Project Structure

```
vending-machine-greedy-vs-dp/
├── algorithms/
│   ├── greedy.py            # Greedy solution
│   ├── greedy_readme.md     # Greedy notes & examples
│   ├── dp.py                # DP solution + coin reconstruction
│   ├── dp_readme.md         # DP walkthrough & explanation
│   └── limited_stock.py     # DP with limited coin stock
├── analysis/
│   ├── benchmark.py         # Running time measurement and graph
│   ├── benchmark_graph.png  # Generated comparison plot
│   ├── complexity.py        # Theoretical complexity summary script
│   └── complexity.md        # Theoretical vs. experimental analysis
├── visualization/
│   └── visualization.py     # Step-by-step DP table filling
├── tests/
│   ├── test_algorithms.py   # Greedy, comparison, integration & benchmark tests
│   ├── test_dp.py           # DP unit tests
│   └── test_limited_stock.py# Limited Stock DP unit tests
├── main.py                  # Interactive CLI integrating all modules
├── README.md
└── requirements.txt
```

## Function Interface

- `greedy(amount, coins)` — returns `{coin: count}` (e.g. `{75: 2}`), `{}` when `amount == 0`, or `None` if no exact change exists.
- `solve_change_dp(amount, coins=DEFAULT_COINS)` — returns a dictionary containing `amount`, `min_coins`, `coins_used` (list of coins, e.g. `[75, 75]`), `dp_table`, and `last_coin`.
- `limited_stock(amount, stock)` — takes `stock = {coin: available}` and returns `{coin: count}`, `{}`, or `None` (in which case `main.py` prints `Exact change only`).

In `main.py`, `coins_list_to_dict()` converts `coins_used` into `{coin: count}` so all three algorithms display in the same format.

## Complexity & Benchmark

`A` = amount, `n` = number of coin types, `S` = total coins in stock.

| Algorithm | Time | Space | Always optimal? |
|---|---|---|---|
| Greedy | O(n log n) | O(n) | No |
| Dynamic Programming | O(A × n) | O(A) | Yes |
| Limited Stock DP | O(A × S) | O(A × n) | Yes |

Experimental results and detailed analysis are documented in [analysis/complexity.md](analysis/complexity.md).

![Running Time Comparison](analysis/benchmark_graph.png)

## Getting Started

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run any module from the project root:

```bash
python main.py                        # interactive Smart Vending Machine menu
python -m visualization.visualization # show DP table steps for a small amount
python -m analysis.benchmark          # measure running times & generate graph
python -m analysis.complexity         # print theoretical complexity summary
python -m pytest -v                   # run all 48 unit & integration tests
```

### Interactive Menu (`main.py`)

1. Calculate change for a snack purchase (compares Greedy, DP, and Limited Stock DP)
2. Show the Greedy counterexample (`{25, 75, 100}`, `amount = 150`)
3. Visualize DP table filling step by step
4. Run benchmark, complexity comparison, and graph

## Team

| Member | Name | Responsibility |
|---|---|---|
| 1 | Habiba | Greedy algorithm and counterexample |
| 2 | Jana | Dynamic Programming and reconstruction |
| 3 | Salma | Limited Stock DP |
| 4 | Mariam | Analysis, benchmark, visualization, integration and testing |
