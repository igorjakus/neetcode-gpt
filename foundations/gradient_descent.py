class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        def f(x):
            return x**2

        def f_prim(x):
            return 2*x

        x = init
        for _ in range(iterations):
            x -= f_prim(x) * learning_rate
        return round(x, 5)
