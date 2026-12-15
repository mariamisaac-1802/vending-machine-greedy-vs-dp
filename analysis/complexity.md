# Complexity Analysis: Theoretical vs. Experimental

Let:
- `A` = target change amount (in piasters)
- `n` = number of coin denominations (`6` for `{25, 50, 100, 500, 1000, 2000}`)
- `S` = total number of coins available in limited stock (`60` in the benchmark: `10` of each denomination)

## 1. Theoretical Complexity

| Algorithm | Time Complexity | Space Complexity | Always Optimal? |
|---|---|---|---|
| Greedy | `O(n log n)` | `O(n)` | No |
| Dynamic Programming | `O(A × n)` | `O(A)` | Yes |
| Limited Stock DP | `O(A × S)` | `O(A × n)` | Yes |

- **Greedy**: Sorts the `n` coin types once (`O(n log n)`) and loops through them once (`O(n)`). Its runtime does **not** depend on `A`. However, it is not guaranteed to find the minimum number of coins on arbitrary coin systems (e.g., `{25, 75, 100}` for `150`).
- **Dynamic Programming**: Computes the minimum coins for every amount from `1` to `A`, trying all `n` coins at each step (`O(A × n)`). It always finds the optimal solution if one exists and reconstructs the actual coins.
- **Limited Stock DP**: Uses a 2D table of size `(n + 1) × (A + 1)` and checks up to `available` copies of each coin, giving `O(A × S)` time in total while respecting stock limits.

## 2. Experimental Results

Measured using `python -m analysis.benchmark` (average over 5 runs per amount):

| Amount (`A`) | Greedy (ms) | DP (ms) | Limited Stock DP (ms) |
|---|---|---|---|
| 500 | 0.0169 | 0.7196 | 4.1719 |
| 1000 | 0.0133 | 1.4285 | 9.2602 |
| 2000 | 0.0136 | 3.2072 | 21.8782 |
| 3000 | 0.0101 | 4.8489 | 33.6333 |
| 4000 | 0.0108 | 6.3662 | 49.2896 |
| 5000 | 0.0107 | 8.0068 | 62.1389 |

## 3. Comparison & Conclusion

1. **Greedy stays nearly constant (~0.01 ms)** across all amounts from `500` to `5000`, confirming `O(n log n)` independence from `A`.
2. **DP grows linearly with `A`**: going from `500` to `1000` (`2×`) increases time from `0.72 ms` to `1.43 ms` (`~2×`), and going from `1000` to `5000` (`5×`) increases time from `1.43 ms` to `8.01 ms` (`~5.6×`), matching `O(A × n)`.
3. **Limited Stock DP also grows linearly with `A`** and is slower than standard DP because it tracks stock limits across all `S` coins (`O(A × S)`).
4. **Which algorithm should the company trust?** Dynamic Programming (and Limited Stock DP when coin inventory is finite). Greedy is slightly faster, but it can return more coins than necessary or fail to make change when a valid solution exists.

See [benchmark_graph.png](benchmark_graph.png) for the visual plot.
