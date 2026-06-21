import torch

x = torch.tensor([1, 2, 4], dtype=torch.float32)
print("x", x)
print("x.shape:", x.shape)

# unsqueeze(1) adds a new dimension at index 1: (3,) -> (3, 1)
x_unsqueezed = x.unsqueeze(1)
print("x.unsqueeze")
print(x_unsqueezed)
print("x_unsqueezed.shape:", x_unsqueezed.shape)

# squeeze(1) removes the dimension at index 1 if its size is 1: (3, 1) -> (3,)
x_squeezed = x_unsqueezed.squeeze(1)
print("x_squeezed")
print(x_squeezed)
print("x_squeezed.shape:", x_squeezed.shape)
