import numpy as np
import matplotlib.pyplot as plt

x = np.array([1, 2, 3, 4, 5, 6])
y = np.array([2.3, 3.8, 6.1, 8.3, 10, 11.9])

x_mean, y_mean = x.mean(), y.mean()
k = np.sum((x - x_mean) * (y - y_mean)) / np.sum((x - x_mean) ** 2)
b = y_mean - k * x_mean

plt.scatter(x, y, color="blue", label="точки")
plt.plot(x, k * x + b, color="red", label=f"y = {k:.2f}x + {b:.2f}")
plt.legend()
plt.grid(True)
plt.show()