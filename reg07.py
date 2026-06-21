import torch

X = torch.tensor([1, 2, 4], dtype=torch.float32)
Y = torch.tensor([1, 3, 3], dtype=torch.float32)

model = torch.nn.Linear(in_features=1, out_features=1)
loss_fn = torch.nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)

epochs = 5000
for epoch in range(epochs):
    # reshape X to (N, 1) for Linear, then back to (N,) to match Y
    Y_pred = model(X.unsqueeze(1)).squeeze(1)
    loss = loss_fn(Y_pred, Y)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if epoch % 1000 == 0:
        w1 = model.weight.item()
        w0 = model.bias.item()
        print(f"Epoch {epoch}: Loss={loss.item():.2f}, w0={w0:.2f}, w1={w1:.2f}")

w1 = model.weight.item()
w0 = model.bias.item()
print(f"Final estimated line: Y = {w0:.2f} + {w1:.2f} * X")
