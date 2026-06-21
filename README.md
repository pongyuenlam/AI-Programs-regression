# AI-Programs-regression

Companion code for *Artificial Intelligence Fundamentals – Machine Learning: Gradient Descent* by Howard Pong Yuen LAM, PhD. Starting from three data points, the book builds up gradient descent step by step: plotting a regression line, measuring its error, deriving the gradient by hand, and finally letting PyTorch compute it automatically.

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

### Chapter 1 - The best line for three points

| Script | Description |
| --- | --- |
| `animate01.py` | Animates the curve y = x² + 2 point by point, showing how Matplotlib draws a graph incrementally |

### Chapter 2 - Python programs to draw line and calculate differences

| Script | Description |
| --- | --- |
| `reg01.py` | Plots the three data points alongside the line Y = 1.0 + 0.57X |
| `reg02.py` | Adds the squared differences and draws the vertical residual lines between each point and the regression line |

### Chapter 3 - Python program to use statistical package

| Script | Description |
| --- | --- |
| `reg03.py` | Uses statsmodels' OLS to fit the intercept and slope automatically, then plots the resulting line and residuals |

### Chapter 7 - Python program for gradient descent

| Script | Description |
| --- | --- |
| `reg04.py` | Animates the squared-error curve against w0 and the gradient-descent steps that converge on its minimum (w1 fixed) |
| `reg05.py` | Animates the squared-error curve against w1 and the gradient-descent steps that converge on its minimum (w0 fixed) |

### Chapter 8 - Python program with NumPy

| Script | Description |
| --- | --- |
| `reg06.py` | Vectorised gradient descent with NumPy, updating w0 and w1 simultaneously across all data points each epoch |

### Chapter 9 - Python program with neural network

| Script | Description |
| --- | --- |
| `demo_squeeze.py` | Demonstrates the PyTorch `unsqueeze`/`squeeze` tensor reshaping used by `reg07.py` |
| `reg07.py` | Represents the regression line as a one-neuron PyTorch `nn.Linear` model, trained with autograd and `optim.SGD` |

Chapters 4, 5, and 6 cover the underlying differentiation and gradient descent theory and do not have accompanying scripts.

### Additional script

| Script | Description |
| --- | --- |
| `reg08.py` | Extra PyTorch example (not in the book) that wraps the model in an `nn.Module` class and plots the learned line with residuals and sum of squared differences |

## Data files

`regression-3-points.xlsx` is the spreadsheet from Chapter 1 used to compute the sum of squared differences for three candidate lines by hand, before moving to Python.

## Book

[Artificial Intelligence Fundamentals – Machine Learning: Gradient Descent](https://leanpub.com/AI-sentence-similarity-clone) by Howard Pong Yuen LAM, PhD.
