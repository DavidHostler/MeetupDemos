import torch
from collections.abc import Callable

class TorchSolver:
    def __init__(self, dim: int, device: str = "cpu") -> None:
        self.dim = dim
        self.device = device

    def double_integrator_torch(
        self,
        f: Callable,
        x_lower: float,
        x_upper: float,
        y_lower: float,
        y_upper: float,
        n: int
    ) -> float:
        dx = (x_upper - x_lower) / (2 * n)
        dy = (y_upper - y_lower) / (2 * n)
        
        # Create grid points
        x = torch.linspace(
            x_lower,
            x_upper - dx,
            n,
        )
        y = torch.linspace(
            y_lower,
            y_upper - dy,
            n,
        )

        # Meshgrid with broadcasting
        X, Y = torch.meshgrid(x, y, indexing="ij")
        X, Y = X.cpu(), Y.cpu()
        # Evaluate function on grid
        values = f(X, Y)

        # Riemann sum
        integral = torch.sum(values) * dx * dy

        return integral.item()
