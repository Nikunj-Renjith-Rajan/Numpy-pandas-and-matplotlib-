import matplotlib.pyplot as plt
import numpy as np

# 1. Generate sample data
np.random.seed(42) # For reproducible results
data_group_a = np.random.normal(100, 10, 200)  # Mean 100, StdDev 10
data_group_b = np.random.normal(90, 20, 200)   # Mean 90, StdDev 20
data_group_c = np.random.normal(80, 30, 200)   # Mean 80, StdDev 30

# Combine into a list to plot them side-by-side
data_collection = [data_group_a, data_group_b, data_group_c]

# 2. Create the figure and axis

# 3. Create the box plot
# patch_artist=True allows us to fill the boxes with color
# vert=True makes the boxes vertical (default), False makes them horizontal
box_plot = plt.boxplot(
    data_collection, 
    patch_artist=True, 
    label=['Group A', 'Group B', 'Group C']
)

# 4. Customizing the appearance (Optional)
# Fill each box with a light blue color
for box in box_plot['boxes']:
    box.set_facecolor('lightblue')
    box.set_edgecolor('black')
    
# Change the color of the median line
for median in box_plot['medians']:
    median.set_color('red')
    median.set_linewidth(2)

# Add titles and labels
plt.title('Comparison of Three Data Groups')
plt.ylabel('Observed Values')
plt.xlabel('Categories')

# Add a subtle grid for easier reading
plt.grid(True, linestyle='--', alpha=0.7)

# 5. Display the plot
plt.show()