from collections.abc import Callable
import math
   
class Solver:
    
    def __init__(self, dim: int) -> None:
        self.dim = dim 
    
    def double_integrator(
        self, f: Callable, x_lower: float, x_upper: float, y_lower: float, y_upper: float, n: int
    ) -> float:
        """
        Compute double integral over multivariable function using Riemann Sum 
        f: function f(x, y) our integrand 
        x_lower, x_upper, y_lower, y_upper: lower and upper bounds of integration 
        n: number of slices into which to break up function along independent variable of domain for sum
        """
        
        # Compute stepsizes for x and y 
        dx, dy = (x_upper - x_lower) / (2 * n), (y_upper - y_lower) / (2 * n)
        
        integral = 0.
        for i in range(n):
            for j in range(n):
                integral += f(x_lower + i * dx, y_lower + j * dy) * dx * dy  
        
        return integral 
        
if __name__ == "__main__":
    solver = Solver(dim=2)
    
    def f(x: float, theta: float) -> float:
        """
        Bitchass function 
        """
        return (x * math.sin(theta)) * math.log(1 + (x * math.cos(theta)) ** 2) / (1 + (x * math.sin(theta)) ** 2) ** (1.5) 
        
    
    result = solver.double_integrator(f, 0., 10., 0., math.pi / 2, 10000)
    print(result)
