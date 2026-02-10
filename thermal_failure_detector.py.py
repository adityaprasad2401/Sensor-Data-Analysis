import matplotlib.pyplot as plt
import numpy as np

# 1. Generate Data (Linear growth + some noise)
time = np.linspace(0, 10, 100)
temp = 20 + 5 * time + np.random.normal(0, 2, 100)

fig, ax = plt.subplots(figsize=(10, 6))

# 2. Plot the data
ax.plot(time, temp, color='blue', label='Sensor Reading')

# 3. Add a "Danger Zone" horizontal line
ax.axhline(y=60, color='red', linestyle='--', alpha=0.7, label='Critical Limit (60°C)')

# 4. FIND THE CROSSING POINT (The Logic)
# We find the index where temp first exceeds 60
crossing_indices = np.where(temp > 60)[0]
if len(crossing_indices) > 0:
    idx = crossing_indices[0] # The very first moment it crossed
    x_fail = time[idx]
    y_fail = temp[idx]

    # 5. THE ANNOTATION
    ax.annotate(
        'Critical Overheat!', 
        xy=(x_fail, y_fail),      # Arrow points here
        xytext=(x_fail - 3, y_fail + 10), # Text box position
        arrowprops=dict(
            facecolor='black', 
            shrink=0.05, 
            width=2, 
            headwidth=8
        ),
        fontsize=12,
        fontweight='bold',
        color='red'
    )

# 6. Styling
ax.set_title("Machine Temperature Profile", fontsize=14)
ax.set_xlabel("Time (seconds)")
ax.set_ylabel("Temperature (°C)")
ax.set_xticks([0, 2, 4, 6, 8, 10]) # Custom Ticks
ax.grid(True, linestyle=':', alpha=0.6)
ax.legend()

plt.show()