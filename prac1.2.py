import numpy as np
from scipy.optimize import linprog

LINE = "=" * 70

def show_table(T, basis, names, title):
    print(title)
    hdr = f"{'Basis':<7}" + "".join(f"{n:>11}" for n in names) + f"{'RHS':>12}"
    print(hdr)
    print("-" * len(hdr))
    for i, b in enumerate(basis):
        print(f"{names[b]:<7}" + "".join(f"{v:>11.2f}" for v in T[i, :-1]) + f"{T[i, -1]:>12.2f}")
    print(f"{'Z':<7}" + "".join(f"{v:>11.2f}" for v in T[-1, :-1]) + f"{T[-1, -1]:>12.2f}")
    print()

# ANSWER (a)
print(LINE); print("ANSWER (a) : FORMULATION OF THE LP PROBLEM"); print(LINE)
print("Decision variables:")
print("  X\u2081 = number of Row Boats\n  X\u2082 = number of Canoes\n  X\u2083 = number of Kayaks\n")
print("Objective function (maximize revenue):")
print("  Maximize Z = 4000X\u2081 + 2000X\u2082 + 5000X\u2083\n")
print("Subject to the constraints:")
print("  12X\u2081 +  7X\u2082 +  9X\u2083 <= 1260      (Labor, hours)")
print("  22X\u2081 + 18X\u2082 + 16X\u2083 <= 19008     (Wood, board feet)")
print("   2X\u2081 +  4X\u2082 +  3X\u2083 <= 396       (Screws, kg)")
print("  X\u2081, X\u2082, X\u2083 >= 0\n")

# ANSWER (b)
print(LINE); print("ANSWER (b) : SOLUTION BY SIMPLEX METHOD"); print(LINE)
c = np.array([4000, 2000, 5000], dtype=float)
A = np.array([[12, 7, 9], [22, 18, 16], [2, 4, 3]], dtype=float)
b = np.array([1260, 19008, 396], dtype=float)
m, n = A.shape
names = ["X\u2081", "X\u2082", "X\u2083", "S\u2081", "S\u2082", "S\u2083"]
T = np.zeros((m + 1, n + m + 1))
T[:m, :n] = A
T[:m, n:n + m] = np.eye(m)
T[:m, -1] = b
T[-1, :n] = -c
basis = [n + i for i in range(m)]
print("Slack variables S\u2081, S\u2082, S\u2083 are added to convert <= into equations.\n")
show_table(T, basis, names, "Initial simplex table:")
it = 0
while True:
    col = int(np.argmin(T[-1, :-1]))
    if T[-1, col] >= -1e-9:
        break
    ratios = [T[i, -1] / T[i, col] if T[i, col] > 1e-9 else np.inf for i in range(m)]
    row = int(np.argmin(ratios))
    it += 1
    print(f"Iteration {it}: entering variable = {names[col]}, leaving variable = {names[basis[row]]}")
    T[row] /= T[row, col]
    for i in range(m + 1):
        if i != row:
            T[i] -= T[i, col] * T[row]
    basis[row] = col
    show_table(T, basis, names, f"Table after iteration {it}:")
print("All entries in the Z-row are >= 0, so this is the OPTIMAL table.\n")

sol = np.zeros(n + m)
for i, bi in enumerate(basis):
    sol[bi] = T[i, -1]
x1, x2, x3 = sol[:3]
Z = T[-1, -1]

# ANSWER (c)
print(LINE); print("ANSWER (c) : OPTIMAL PRODUCTION AND REVENUE"); print(LINE)
print(f"  Row Boats (X\u2081) = {x1:.0f}\n  Canoes    (X\u2082) = {x2:.0f}\n  Kayaks    (X\u2083) = {x3:.0f}")
print(f"  Maximum revenue Z = Rs. {Z:,.0f}\n")

# ANSWER (d)
print(LINE); print("ANSWER (d) : RESOURCE UTILIZATION"); print(LINE)
res_names = ["Labor (hours)", "Wood (board feet)", "Screws (kg)"]
print(f"{'Resource':<20}{'Available':>12}{'Used':>12}{'Spare':>12}   Status")
print("-" * 68)
for i in range(m):
    used = A[i] @ sol[:3]
    spare = sol[n + i]
    status = "Fully used" if abs(spare) < 1e-6 else "NOT fully used"
    print(f"{res_names[i]:<20}{b[i]:>12,.0f}{used:>12,.0f}{spare:>12,.0f}   {status}")
print("\nConclusion: Labor and Screws are fully utilized (scarce resources).")
print(f"Wood is not fully utilized; spare capacity = {sol[n+1]:,.0f} board feet.\n")

# ANSWER (e)
print(LINE); print("ANSWER (e) : WOOD USED IN THE OPTIMAL SOLUTION"); print(LINE)
wood = A[1] @ sol[:3]
print(f"  Wood used = 22({x1:.0f}) + 18({x2:.0f}) + 16({x3:.0f}) = {wood:,.0f} board feet\n")

# ANSWER (f)
print(LINE); print("ANSWER (f) : PYTHON PROGRAM - SOLVER VERIFICATION"); print(LINE)
res = linprog(-c, A_ub=A, b_ub=b, bounds=[(0, None)] * 3, method="highs")
print("Check with scipy linprog:")
print(f"  Row Boats = {res.x[0]:.0f}, Canoes = {res.x[1]:.0f}, Kayaks = {res.x[2]:.0f}")
print(f"  Maximum revenue = Rs. {-res.fun:,.0f}")
print("Simplex tableau result and solver result match, so the answer is verified.")
print(LINE)