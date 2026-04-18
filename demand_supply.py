import matplotlib.pyplot as plt
import numpy as np


def demand_line():
    xpoints = np.array([0, 6, 7, 9])
    ypoints = np.array([0, 50, 100, 150])

    plt.plot(xpoints, ypoints)
    plt.show()


print(np.array([0, 6]))