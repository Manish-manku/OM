# Practical 4.2 (Example 3) - Kuhn-Tucker conditions
# Minimise z = x1^2 + x2^2   s.t.  x1 + x2 >= 4,  2x1 + x2 >= 5,  x1, x2 >= 0
import sympy as sp
from itertools import product

x1, x2, l1, l2 = sp.symbols('x1 x2 lam1 lam2', real=True)
z = x1**2 + x2**2
g1 = 4 - x1 - x2            # written as g(x) <= 0
g2 = 5 - 2*x1 - x2
L = z + l1*g1 + l2*g2       # Lagrangian (minimisation)

print("Lagrangian L =", L)
stat = [sp.diff(L, x1), sp.diff(L, x2)]
print("Stationarity: dL/dx1 =", stat[0], "= 0 ;  dL/dx2 =", stat[1], "= 0")
print("Complementary slackness: lam1*g1 = 0, lam2*g2 = 0")
print("Feasibility: g1 <= 0, g2 <= 0 ;  Multipliers: lam1, lam2 >= 0\n")

# Try every combination of active / inactive constraints
found = []
for a1, a2 in product([True, False], repeat=2):
    eqs = list(stat)
    eqs += [g1] if a1 else [l1]          # active -> g1 = 0 ; inactive -> lam1 = 0
    eqs += [g2] if a2 else [l2]
    s = sp.solve(eqs, [x1, x2, l1, l2], dict=True)
    if not s:
        print(f"Case g1 {'active' if a1 else 'inactive'}, g2 {'active' if a2 else 'inactive'}: no solution")
        continue
    s = s[0]
    vals = {k: s[k] for k in (x1, x2, l1, l2)}
    ok = (g1.subs(vals) <= 0 and g2.subs(vals) <= 0 and vals[l1] >= 0 and vals[l2] >= 0
          and vals[x1] >= 0 and vals[x2] >= 0)
    print(f"Case g1 {'active' if a1 else 'inactive'}, g2 {'active' if a2 else 'inactive'}: "
          f"x1={vals[x1]}, x2={vals[x2]}, lam1={vals[l1]}, lam2={vals[l2]}  ->  "
          f"{'SATISFIES all KT conditions' if ok else 'rejected'}")
    if ok:
        found.append(vals)

best = found[0]
print(f"\nOptimum: x1 = {best[x1]}, x2 = {best[x2]}, min z = {z.subs(best)}")

# Tangent (graphical) check from the book
print("\nGraphical/tangent check:")
print("  Line x1 + x2 = 4 is tangent to circle where x1 = x2      -> (2, 2)")
print("  Line 2x1 + x2 = 5 is tangent to circle where x1 = 2*x2   -> (2, 1)")
print("  (2,1): 2+1 = 3 < 4  -> violates x1 + x2 >= 4, so it is outside the feasible region")

# SciPy cross-check
from scipy.optimize import minimize
r = minimize(lambda x: x[0]**2 + x[1]**2, [3, 3], bounds=[(0, None)]*2,
             constraints=[{'type': 'ineq', 'fun': lambda x: x[0] + x[1] - 4},
                          {'type': 'ineq', 'fun': lambda x: 2*x[0] + x[1] - 5}])
print(f"\nSciPy check: x1 = {r.x[0]:.4f}, x2 = {r.x[1]:.4f}, min z = {r.fun:.4f}")