import matplotlib.pyplot as plt
import numpy as np
# OLS = Ordinary Least Squares
# statsmodels provides OLS regression with detailed statistical output
import statsmodels.api as sm
X = np.array([1, 2, 4])
Y = np.array([1, 3, 3])
# add a column of 1s so OLS fits an intercept term, not just a slope through the origin
X_const = sm.add_constant(X)
# define the ordinary least squares model (not yet fitted)
model = sm.OLS(Y, X_const)
# fit the model to the data, computing the regression coefficients
results = model.fit()
intercept, slope = results.params
line_Y = intercept + slope * X
squared_diff = (Y - line_Y) ** 2
sum_squared_diff = np.sum(squared_diff)
print(f"Intercept: {intercept:.2f}, Slope: {slope:.2f}")
print(f"Sum of squared differences: {sum_squared_diff:.2f}")
plt.scatter(X, Y, color='blue', label='Data points')
plt.plot(X, line_Y, color='red', label=f'Y = {intercept:.2f} + {slope:.2f}X')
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

