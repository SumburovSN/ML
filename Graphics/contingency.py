import numpy as np
import matplotlib.pyplot as plt
data_vector = np.array([1, 2, 3, 4, 1, 2, 4, 4, 2, 4, 4])

# 1. Use NumPy to get unique values and their counts
unique_values, counts = np.unique(data_vector, return_counts=True)

# The 'counts' array is your frequency table (contingency table for 1 variable)
print(f"unique_values array (the 'table'): {unique_values}")
print(f"Counts array (the 'table'): {counts}")

plt.bar(unique_values, counts)
plt.show()
