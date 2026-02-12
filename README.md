# Double Integral Solver (Riemann Sum)

This repository contains a simple Python implementation for numerically computing **double integrals** of bivariate functions using a **Riemann sum approximation**.

The core logic is implemented in the `Solver` class, which approximates a double integral over a rectangular domain by discretizing the domain into small rectangles and summing their contributions.

---

## Features

- Numerical approximation of 2D integrals
- Simple, dependency-light implementation
- Works with arbitrary callable functions `f(x, y)`
- Configurable integration bounds and resolution

---

## File Overview

### `double_integral.py`

Contains:
- `Solver` class for numerical integration
- `double_integrator` method implementing a Riemann sum
- Example usage under `if __name__ == "__main__":`

---

## How It Works

The double integral

\[
\int_{y_{\text{lower}}}^{y_{\text{upper}}}
\int_{x_{\text{lower}}}^{x_{\text{upper}}}
f(x, y)\,dx\,dy
\]

is approximated by dividing the domain into a grid and summing:

\[
\sum f(x_i, y_j)\,\Delta x\,\Delta y
\]

where:
- `n` controls the resolution of the grid
- larger `n` ⇒ higher accuracy (but slower runtime)

---

## Usage

### Basic Example

```python
import math
from double_integral import Solver

solver = Solver(dim=2)

def f(x, y):
    return x * y

result = solver.double_integrator(
    f,
    x_lower=0.0,
    x_upper=1.0,
    y_lower=0.0,
    y_upper=1.0,
    n=1000
)

print(result)
