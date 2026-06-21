import numpy as np
X = np.array([1, 2, 4], dtype=float)
Y = np.array([1, 3, 3], dtype=float)
w0 = 0.0  # intercept
w1 = 0.0  # slope
learning_rate = 0.01
epochs = 5000
for epoch in range(epochs):
    Y_pred = w0 + w1 * X
    dw0 = np.mean(Y_pred - Y)*2
    dw1 = np.mean((Y_pred - Y) * X)*2
    w0 = w0 - learning_rate * dw0
    w1 = w1 - learning_rate * dw1
    if epoch % 1000 == 0:
        loss = np.mean((Y_pred - Y) ** 2)
        print(f"Epoch {epoch}: Loss={loss:.2f}, w0={w0:.2f}, w1={w1:.2f}")
print(f"Final estimated line: Y = {w0:.2f} + {w1:.2f} * X")


