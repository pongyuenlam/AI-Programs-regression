import matplotlib.pyplot as plt
import numpy as np
X = np.array([1, 2, 4])
Y = np.array([1, 3, 3])
plt.scatter(X, Y, color='blue', label='Data points')
line_Y = 1.0 + 0.57 * X
plt.plot(X, line_Y, color='red', label='Y = 1.0 + 0.57X')
plt.xlabel('X')
plt.ylabel('Y')
plt.xlim(0,5)
plt.ylim(0,4)
plt.title('Plot of Data Points and Line')
plt.legend()
plt.grid(True)
plt.show()
