# AI-Programs-regression

A collection of Python scripts that build up gradient descent step by step: plotting a regression line, measuring its error, deriving the gradient by hand, and finally letting PyTorch compute it automatically.

## Setup

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Scripts

### 1. The best line for three points

| Script | Description |
| --- | --- |
| `animate01.py` | Animates the curve y = x² + 2 point by point, showing how Matplotlib draws a graph incrementally |

### 2. Python programs to draw line and calculate differences

| Script | Description |
| --- | --- |
| `reg01.py` | Plots the three data points alongside the line Y = 1.0 + 0.57X |
| `reg02.py` | Adds the squared differences and draws the vertical residual lines between each point and the regression line |

### 3. Python program to use statistical package

| Script | Description |
| --- | --- |
| `reg03.py` | Uses statsmodels' OLS to fit the intercept and slope automatically, then plots the resulting line and residuals |

### 4. Python program for gradient descent

| Script | Description |
| --- | --- |
| `reg04.py` | Animates the squared-error curve against w0 and the gradient-descent steps that converge on its minimum (w1 fixed) |
| `reg05.py` | Animates the squared-error curve against w1 and the gradient-descent steps that converge on its minimum (w0 fixed) |

### 5. Python program with NumPy

| Script | Description |
| --- | --- |
| `reg06.py` | Vectorised gradient descent with NumPy, updating w0 and w1 simultaneously across all data points each epoch |

### 6. Python program with neural network

| Script | Description |
| --- | --- |
| `demo_squeeze.py` | Demonstrates the PyTorch `unsqueeze`/`squeeze` tensor reshaping used by `reg07.py` |
| `reg07.py` | Represents the regression line as a one-neuron PyTorch `nn.Linear` model, trained with autograd and `optim.SGD` |

## Data files

`regression-3-points.xlsx` is the spreadsheet used in the first script above to compute the sum of squared differences for three candidate lines by hand, before moving to Python.
