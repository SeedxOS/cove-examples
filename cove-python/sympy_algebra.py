# SymPy: math with symbols instead of numbers, like on paper. Expands and factors, solves
# equations, differentiates and integrates, and finds a limit. SymPy comes with Cove Python.
import sympy as sp

x, y = sp.symbols("x y")

expression = (x + 2) ** 3
print("Expand (x + 2)^3:          ", sp.expand(expression))
print("Factor x^2 - 5x + 6:       ", sp.factor(x**2 - 5 * x + 6))
print("Simplify sin^2 + cos^2:    ", sp.simplify(sp.sin(x) ** 2 + sp.cos(x) ** 2))

print("Solve x^2 = 2:             ", sp.solve(sp.Eq(x**2, 2), x))
system = sp.solve([sp.Eq(3 * x + 2 * y, 12), sp.Eq(x - y, -1)], [x, y])
print("Solve 3x + 2y = 12, x - y = -1:", system)

f = x**3 * sp.exp(-x)
print("d/dx of x^3 e^-x:          ", sp.factor(sp.diff(f, x)))
print("Integral of x^3 e^-x, 0..oo:", sp.integrate(f, (x, 0, sp.oo)))
print("Limit of sin(x)/x at 0:    ", sp.limit(sp.sin(x) / x, x, 0))
print("Taylor series of cos(x):   ", sp.series(sp.cos(x), x, 0, 8))

print("\nThe same derivative, drawn as on paper:")
sp.pprint(sp.Eq(sp.Derivative(f, x), sp.diff(f, x)), use_unicode=True)
print("\nIn LaTeX:", sp.latex(sp.Integral(f, (x, 0, sp.oo))))
print("Pi to 50 digits:", sp.N(sp.pi, 50))
