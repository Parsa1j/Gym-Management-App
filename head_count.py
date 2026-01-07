import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from utils import record_headcount_logic, view_headcount_logic, avg_headcount_per_day_logic
from utils import avg_headcount_per_week_logic, plot_headcount_over_time_logic



def record_headcount_cli():
    num_ = input("Enter current number of members in the gym: ")
    if num_ == 'q':
        return

    try:
        count = int(num_)
    except ValueError:
        print("Invalid number. Try again.")
        return

    result = record_headcount_logic(count)
    print(result)


def view_headcount_cli():
    rows = view_headcount_logic()

    print("\n--- Headcount History ---")
    for row in rows:
        record_id, timestamp, count = row
        print(f"Record #{record_id} | {timestamp} | Count: {count}")
    print("-------------------------\n")


def avg_headcount_per_day_cli():
    rows = avg_headcount_per_day_logic()

    print("\n--- Average Headcount per Day ---")
    for day, avg_count in rows:
        print(f"{day}: {avg_count:.2f}")
    print("---------------------------------\n")


def avg_headcount_per_week_cli():
    rows = avg_headcount_per_week_logic()

    print("\n--- Average Headcount per Week ---")
    for week, avg_count in rows:
        print(f"Week {week}: {avg_count:.2f}")
    print("---------------------------------\n")


def plot_headcount_over_time_cli():
    rows = plot_headcount_over_time_logic()

    if not rows:
        print("No headcount data to plot.")
        return

    timestamps = [row[0] for row in rows]
    counts = [row[1] for row in rows]

    plt.style.use("seaborn-v0_8")  # cleaner look

    plt.figure(figsize=(12, 6))
    plt.plot(
        timestamps, counts,
        marker="o", markersize=6,
        linestyle="-", linewidth=2,
        color="royalblue", label="Headcount"
    )

    # X-axis formatting (for datetime data)
    plt.xticks(rotation=25, fontsize=10)
    plt.yticks(fontsize=10)

    # Labels & title
    plt.xlabel("Time", fontsize=12, fontweight="bold")
    plt.ylabel("Headcount", fontsize=12, fontweight="bold")
    plt.title("Gym Headcount Over Time", fontsize=14, fontweight="bold")

    # Grid and legend
    plt.grid(True, which="major", linestyle="--", alpha=0.5)
    plt.legend(fontsize=10)

    # Clean up borders
    for spine in ["top", "right"]:
        plt.gca().spines[spine].set_visible(False)

    plt.tight_layout()
    plt.show()

