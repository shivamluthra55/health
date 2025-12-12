import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime
import random

# Sample progress data
progress_data = {
    "Weightlifting": [
        {"date": "2025-09-01", "weight": 40},
        {"date": "2025-09-05", "weight": 45},
        {"date": "2025-09-10", "weight": 50},
        {"date": "2025-09-15", "weight": 55},
        {"date": "2025-09-20", "weight": 60},
    ],
    "Running": [
        {"date": "2025-09-01", "distance": 2},
        {"date": "2025-09-05", "distance": 3},
        {"date": "2025-09-10", "distance": 4},
        {"date": "2025-09-15", "distance": 5},
        {"date": "2025-09-20", "distance": 6},
    ]
}

# 🎨 Custom plot style
plt.style.use('seaborn-vivid')
fig, ax = plt.subplots(figsize=(10, 6))

# 🧠 Function to plot progress
def plot_progress(activity, key, color, emoji):
    dates = [datetime.strptime(entry["date"], "%Y-%m-%d") for entry in progress_data[activity]]
    values = [entry[key] for entry in progress_data[activity]]

    ax.plot(dates, values, marker='o', label=f"{activity} {emoji}", color=color, linewidth=2)
    
    # Add emoji markers
    for i, val in enumerate(values):
        ax.text(dates[i], val + 0.5, emoji, fontsize=12, ha='center')

# 📊 Plot both activities
plot_progress("Weightlifting", "weight", "crimson", "🏋️")
plot_progress("Running", "distance", "teal", "🏃")

# 🧾 Format the graph
ax.set_title("Shivam's Fitness Progress Tracker", fontsize=16, fontweight='bold')
ax.set_xlabel("Date")
ax.set_ylabel("Performance")
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %d'))
ax.grid(True)
ax.legend()
plt.tight_layout()
plt.show()

# 🧮 Terminal Summary
def show_summary():
    print("\n📋 Progress Summary:")
    for activity in progress_data:
        values = [v.get("weight") or v.get("distance") for v in progress_data[activity]]
        change = values[-1] - values[0]
        emoji = "📈" if change > 0 else "📉"
        print(f" - {activity}: {values[0]} → {values[-1]} ({change:+}) {emoji}")

show_summary()