"""
Theoretical complexity summary for the Smart Vending Machine algorithms.
"""

COMPLEXITY_TABLE = [
    {
        "algorithm": "Greedy",
        "time": "O(n log n)",
        "space": "O(n)",
        "optimal": "No",
        "notes": "Sorts n coin types once; fast, but can fail on non-standard coin sets.",
    },
    {
        "algorithm": "Dynamic Programming",
        "time": "O(A * n)",
        "space": "O(A)",
        "optimal": "Yes",
        "notes": "Fills a table from 0 to amount A checking n coins at each step.",
    },
    {
        "algorithm": "Limited Stock DP",
        "time": "O(A * S)",
        "space": "O(A * n)",
        "optimal": "Yes",
        "notes": "Handles finite coin counts where S is the total number of coins in stock.",
    },
]


def print_theoretical_complexity():
    """Print the theoretical time and space complexity for all algorithms."""
    print("=" * 75)
    print("Theoretical Complexity Summary (A = amount, n = coin types, S = total stock)")
    print("=" * 75)
    print(f"{'Algorithm':<22} {'Time':<12} {'Space':<10} {'Optimal?':<10} Notes")
    print("-" * 75)

    for row in COMPLEXITY_TABLE:
        print(
            f"{row['algorithm']:<22} "
            f"{row['time']:<12} "
            f"{row['space']:<10} "
            f"{row['optimal']:<10} "
            f"{row['notes']}"
        )
    print("=" * 75)


if __name__ == "__main__":
    print_theoretical_complexity()
