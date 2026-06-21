import matplotlib.pyplot as plt
import numpy as np
X = np.array([1, 2, 4])
Y = np.array([1, 3, 3])
line_Y = 1.0 + 0.57 * X
squared_diff = (Y - line_Y) ** 2
sum_squared_diff = np.sum(squared_diff)
plt.scatter(X, Y, color='blue', label='Data points')
plt.plot(X, line_Y, color='red', label='Y = 1.0 + 0.57X')
for x, y, ly in zip(X, Y, line_Y):
    plt.vlines(x, y, ly, colors='purple', linestyles='solid')
plt.xlabel('X')
plt.ylabel('Y')
plt.xlim(0,5)
plt.ylim(0,4)
plt.title('Data Points, Regression Line, and Vertical Differences')
plt.legend()
plt.grid(True)
plt.text(max(X), min(Y), f'Sum of squared differences: {sum_squared_diff:.2f}', 
         horizontalalignment='right', verticalalignment='bottom', color='black', fontsize=10)
plt.show()

