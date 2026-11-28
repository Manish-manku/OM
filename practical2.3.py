# Practical 2.3 : Garment owner - LPP and Gomory's fractional cutting plane
# Max Z = 1*x1 + 4*x2 (x1 = Zee-shirts, x2 = Button-down shirts)
# s.t. 2*x1 + 4*x2 <= 7 (Tailor A hours)
# 5*x1 + 3*x2 <= 15 (Tailor B hours)
# x1, x2 >= 0 and integer
from fractions import Fraction as F
from math import floor
import numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
# ----------------------------------------------------------------------
# Part (a) : LP solved with simplex tableau (exact arithmetic via Fraction)
# ----------------------------------------------------------------------
names = ["x1", "x2", "s1", "s2"]
T = [[F(2), F(4), F(1), F(0), F(7)], # rows: coefficients ... | RHS
 [F(5), F(3), F(0), F(1), F(15)]]
z = [F(-1), F(-4), F(0), F(0), F(0)] # row0 : Zj - Cj | Z value
basis = [2, 3] # s1, s2 are the starting basic variables
expr = {"x1": (0, 1, 0), "x2": (0, 0, 1), # every variable as c0 + c1*x1 + c2*x2
 "s1": (7, -2, -4), "s2": (15, -5, -3)}
def show(title):
 print(f"\n{title}")
 print(f"{'Basis':>6} " + " ".join(f"{n:>6}" for n in names) + f" {'RHS':>7}")
 for r, row in enumerate(T):
 print(f"{names[basis[r]]:>6} " + " ".join(f"{str(v):>6}" for v in row))
 print(f"{'Zj-Cj':>6} " + " ".join(f"{str(v):>6}" for v in z))
def pivot(r, c):
 p = T[r][c]
 T[r] = [v / p for v in T[r]]
 for k in range(len(T)):
 if k != r and T[k][c] != 0:
 f = T[k][c]
 T[k] = [a - f * b for a, b in zip(T[k], T[r])]
 global z
 f = z[c]
 z = [a - f * b for a, b in zip(z, T[r])]
 basis[r] = c
def primal_simplex():
 it = 0
 while min(z[:-1]) < 0:
 c = min(range(len(names)), key=lambda j: z[j]) # entering
 ratios = [(T[r][-1] / T[r][c], r) for r in range(len(T)) if T[r][c] > 0]
 _, r = min(ratios) # leaving
 print(f"Iteration {it}: {names[c]} enters, {names[basis[r]]} leaves")
 pivot(r, c); it += 1
def dual_simplex():
 while min(row[-1] for row in T) < 0:
 r = min(range(len(T)), key=lambda k: T[k][-1]) # leaving
 cand = [(z[j] / -T[r][j], j) for j in range(len(names)) if T[r][j] < 0]
 _, c = min(cand) # entering
 print(f" Dual simplex: {names[c]} enters, {names[basis[r]]} leaves")
 pivot(r, c)
def solution():
 sol = {n: F(0) for n in names}
 for r, b in enumerate(basis):
 sol[names[b]] = T[r][-1]
 return sol
show("Initial simplex tableau")
primal_simplex()
show("Optimal LP tableau")
sol = solution()
print(f"\nLP optimum : x1 = {sol['x1']}, x2 = {sol['x2']}, Z = {z[-1]} "
 f"({float(sol['x2']):.2f}, Z = {float(z[-1]):.2f})")
# ----------------------------------------------------------------------
# Part (b) : Gomory's fractional cuts
# ----------------------------------------------------------------------
def frac(v): return v - floor(v)
def add_cut(r):
 """Gomory cut from row r: -sum(f_j * v_j) + g = -f_0"""
 global z
 f = [frac(v) for v in T[r]]
 k = len(names)
 g = f"g{sum(n.startswith('g') for n in names) + 1}"
 # cut written in x1,x2 : g = -f0 + sum f_j * v_j
 c0, c1, c2 = -f[-1], F(0), F(0)
 for j in range(k):
 a0, a1, a2 = expr[names[j]]
 c0 += f[j] * a0; c1 += f[j] * a1; c2 += f[j] * a2
 expr[g] = (c0, c1, c2)
 for row in T: row.insert(k, F(0))
 z.insert(k, F(0))
 names.append(g)
 new = [-v for v in f[:k]] + [F(1), -f[-1]]
 T.append(new); basis.append(k)
 print(f"\nCut {g} from row of {names[basis[r]]}: "
 f"{' + '.join(f'{f[j]}*{names[j]}' for j in range(k) if f[j] != 0)} >= {f[-1]}")
 print(f" in terms of x1, x2 : {c1}*x1 + {c2}*x2 >= {-c0}")
cut_no = 0
while True:
 fr = [(frac(T[r][-1]), r) for r in range(len(T)) if frac(T[r][-1]) != 0]
 if not fr:
 break
 _, r = max(fr, key=lambda t: (t[0], -t[1])) # largest fractional part (ties: first row)
 cut_no += 1
 add_cut(r)
 dual_simplex()
 show(f"Tableau after cut {cut_no}")
 s = solution()
 print(f" Current solution : x1 = {s['x1']}, x2 = {s['x2']}, Z = {z[-1]}")
s = solution()
print(f"\nOptimal INTEGER solution : x1 = {s['x1']}, x2 = {s['x2']}, Z = Rs. {z[-1]}")
# ----------------------------------------------------------------------
# Cross-check with SciPy
# ----------------------------------------------------------------------
c = [-1, -4]
A = [[2, 4], [5, 3]]; b = [7, 15]
lp = linprog(c, A_ub=A, b_ub=b, bounds=[(0, None)] * 2)
ip = milp(c, constraints=LinearConstraint(A, ub=b), integrality=[1, 1], bounds=Bounds(0, np.inf))
print(f"\nSciPy LP : x = {np.round(lp.x, 4)}, Z = {-lp.fun:.4f}")
print(f"SciPy MILP : x = {ip.x}, Z = {-ip.fun:.4f}")
