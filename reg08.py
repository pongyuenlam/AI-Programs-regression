import torch
import torch.nn as nn
import matplotlib.pyplot as plt
import numpy as np

# Data points
X_np = np.array([1, 2, 4], dtype=np.float32)
Y_np = np.array([1, 3, 3], dtype=np.float32)


# Convert numpy arrays to torch tensors and reshape for PyTorch model
X = torch.from_numpy(X_np).reshape(-1, 1)
Y = torch.from_numpy(Y_np).reshape(-1, 1)

# Define a simple linear regression model (one linear layer)
class LinearRegressionModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.linear = nn.Linear(1, 1)  # input dimension 1, output dimension 1
    
    def forward(self, x):
        return self.linear(x)

# Instantiate model
model = LinearRegressionModel()

# Loss function and optimizer
criterion = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)

# Training the model
epochs = 5000
for epoch in range(epochs):
    model.train()
    optimizer.zero_grad()
    outputs = model(X)
    loss = criterion(outputs, Y)
    loss.backward()
    optimizer.step()

# After training, extract learned parameters (intercept and slope)
intercept = model.linear.bias.item()
slope = model.linear.weight.item()

# Generate predicted Y values from the model
with torch.no_grad():
    predicted_Y = model(X).numpy().flatten()

# Calculate sum of squared differences
squared_diff = (Y_np - predicted_Y) ** 2
sum_squared_diff = np.sum(squared_diff)

# Plot data points
plt.scatter(X_np, Y_np, color='blue', label='Data points')

# Plot the regression line learned by the model
plt.plot(X_np, predicted_Y, color='red', label=f'Y = {intercept:.2f} + {slope:.2f}X')

# Draw vertical lines from each point to the regression line
for x_val, y_val, y_pred in zip(X_np, Y_np, predicted_Y):
    plt.vlines(x_val, y_val, y_pred, colors='purple', linestyles='solid')

# Add labels, title, legend, and grid
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Linear Regression using PyTorch Neural Network')
plt.legend()
plt.grid(True)

# Display sum of squared differences at bottom right corner of plot
plt.text(max(X_np), min(Y_np), f'Sum of squared differences: {sum_squared_diff:.2f}', 
         horizontalalignment='right', verticalalignment='bottom', color='black', fontsize=10)

# Show plot
plt.show()

# Print learned coefficients and sum of squared differences
print(f"Learned intercept: {intercept:.2f}")
print(f"Learned slope: {slope:.2f}")
print(f"Sum of squared differences: {sum_squared_diff:.2f}")
