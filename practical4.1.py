# Practical 4.1 - Wolfe's method for Quadratic Programming
# Max Z = 4x1 + 6x2 - 2x1^2 - 2x1x2 - 2x2^2   s.t.  x1 + 2x2 <= 2,  x1, x2 >= 0
import numpy as np
from fractions import Fraction as F

names = ['x1', 'x2', 'lam1', 'mu1', 'mu2', 'v1', 'v2', 's1']
# Modified LP (Kuhn-Tucker conditions + artificial variables v1, v2)
A = np.array([[4, 2, 1, -1,  0, 1, 0, 0],      # 4x1 + 2x2 + lam1 - mu1        + v1       = 4
              [2, 4, 2,  0, -1, 0, 1, 0],      # 2x1 + 4x2 + 2lam1       - mu2      + v2  = 6
              [1, 2, 0,  0,  0, 0, 0, 1]],     #  x1 + 2x2                              + s1 = 2
             dtype=object)
A = np.vectorize(F)(A)
b = np.array([F(4), F(6), F(2)], dtype=object)
c = np.array([0, 0, 0, 0, 0, -1, -1, 0], dtype=object)   # Max Zv = -v1 - v2
c = np.vectorize(F)(c)
# complementary slackness pairs: x1*mu1 = 0, x2*mu2 = 0, lam1*s1 = 0
partner = {0: 3, 3: 0, 1: 4, 4: 1, 2: 7, 7: 2}

basis = [5, 6, 7]                      # v1, v2, s1 form the starting basis

def delta(A, c, basis):
    cb = np.array([c[j] for j in basis], dtype=object)
    return np.array([cb.dot(A[:, j]) - c[j] for j in range(A.shape[1])], dtype=object)

def show(title, A, b, basis):
    cb = np.array([c[j] for j in basis], dtype=object)
    d = delta(A, c, basis)
    z = cb.dot(b)
    print(f"\n{title}")
    print(f"{'Basis':>6s}{'XB':>8s}" + "".join(f"{n:>8s}" for n in names))
    for r, j in enumerate(basis):
        print(f"{names[j]:>6s}{str(b[r]):>8s}" + "".join(f"{str(A[r, k]):>8s}" for k in range(len(names))))
    print(f"{'Zv='+str(z):>14s}" + "".join(f"{str(x):>8s}" for x in d))

show("Starting Table", A, b, basis)
it = 0
while True:
    d = delta(A, c, basis)
    # restricted entry: a variable cannot enter if its complementary partner is in the basis
    allowed = [j for j in range(len(names))
               if d[j] < 0 and not (j in partner and partner[j] in basis)]
    if not allowed:
        break
    e = min(allowed, key=lambda j: (d[j], j))             # most negative delta
    ratios = [(b[r] / A[r, e], r) for r in range(3) if A[r, e] > 0]
    _, r = min(ratios)
    leaving = names[basis[r]]
    piv = A[r, e]
    A[r] = A[r] / piv; b[r] = b[r] / piv
    for i in range(3):
        if i != r:
            f = A[i, e]
            A[i] = A[i] - f * A[r]; b[i] = b[i] - f * b[r]
    basis[r] = e
    it += 1
    show(f"Iteration {it}: {names[e]} enters, {leaving} leaves", A, b, basis)

sol = {names[j]: b[r] for r, j in enumerate(basis)}
x1, x2 = sol.get('x1', F(0)), sol.get('x2', F(0))
print("\nFinal basic solution:", {k: str(v) for k, v in sol.items()})
print(f"Artificial variables out of basis (Zv = 0)? ->", 'v1' not in sol and 'v2' not in sol)
Z = 4*x1 + 6*x2 - 2*x1**2 - 2*x1*x2 - 2*x2**2
print(f"\nOptimal solution: x1 = {x1} = {float(x1):.4f}, x2 = {x2} = {float(x2):.4f}")
print(f"Maximum Z = {Z} = {float(Z):.4f}")

# ---- Cross-check with SciPy ----
from scipy.optimize import minimize
f = lambda x: -(4*x[0] + 6*x[1] - 2*x[0]**2 - 2*x[0]*x[1] - 2*x[1]**2)
r = minimize(f, [0.1, 0.1], bounds=[(0, None)]*2,
             constraints=[{'type': 'ineq', 'fun': lambda x: 2 - x[0] - 2*x[1]}])
print(f"\nSciPy check: x1 = {r.x[0]:.4f}, x2 = {r.x[1]:.4f}, Max Z = {-r.fun:.4f}")