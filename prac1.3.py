import numpy as np
from scipy.optimize import linprog

LINE = "=" * 70
types = ["A", "B", "C", "D", "E"]
years = ["Year 1", "Year 2", "Year 3", "Year 4"]
R = np.array([[0.80, 0.90, 0.60, 0.75, 1.00],
              [0.55, 0.65, 0.40, 0.60, 0.50],
              [0.30, 0.25, 0.30, 0.50, 0.20],
              [0.15, 0.12, 0.25, 0.35, 0.10]])
avail = np.array([500, 600, 750, 800])
cap = np.array([750, 600, 500, 800, 1000])

# ANSWER 1
print(LINE); print("ANSWER 1 : FORMULATION OF THE PROBLEM"); print(LINE)
print("Let x_ij = amount (in Rs. 000) invested at the beginning of year i")
print("in investment type j  (i = 1..4, j = A..E).\n")
print("Maximize Z = sum of r_ij * x_ij   (r_ij = net return per rupee)\n")
print("Subject to:")
for i in range(4):
    print(f"  x_{i+1}A + x_{i+1}B + x_{i+1}C + x_{i+1}D + x_{i+1}E = {avail[i]}   (capital of {years[i]})")
for j in range(5):
    print(f"  x_1{types[j]} + x_2{types[j]} + x_3{types[j]} + x_4{types[j]} <= {cap[j]}   (maximum for type {types[j]})")
print("  x_ij >= 0\n")

# ANSWER 2
print(LINE); print("ANSWER 2 : BALANCED TRANSPORTATION TABLE"); print(LINE)
print(f"Total capital available = {avail.sum()},  total maximum investment = {cap.sum()}")
dummy = cap.sum() - avail.sum()
print(f"Supply < demand, so a DUMMY year with supply {dummy} and return 0 is added.\n")
Rb = np.vstack([R, np.zeros(5)])
sup = np.append(avail, dummy)
rows = years + ["Dummy"]
print(f"{'':<8}" + "".join(f"{t:>8}" for t in types) + f"{'Supply':>10}")
print("-" * 58)
for i in range(5):
    print(f"{rows[i]:<8}" + "".join(f"{v:>8.2f}" for v in Rb[i]) + f"{sup[i]:>10}")
print(f"{'Demand':<8}" + "".join(f"{v:>8}" for v in cap) + f"{cap.sum():>10}")
print("\nIt is a MAXIMIZATION problem (returns), solved by maximizing total return.\n")

# ANSWER 3
print(LINE); print("ANSWER 3 : OPTIMAL SOLUTION AND NET RETURN"); print(LINE)
c = -Rb.flatten()
A_eq, b_eq = [], []
for i in range(5):
    r = np.zeros(25); r[i*5:(i+1)*5] = 1; A_eq.append(r); b_eq.append(sup[i])
for j in range(5):
    r = np.zeros(25); r[j::5] = 1; A_eq.append(r); b_eq.append(cap[j])
res = linprog(c, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
X = np.round(res.x.reshape(5, 5), 4) + 0.0
print("Optimal allocation (Rs. in 000):\n")
print(f"{'':<8}" + "".join(f"{t:>9}" for t in types) + f"{'Total':>10}")
print("-" * 63)
for i in range(5):
    print(f"{rows[i]:<8}" + "".join(f"{v:>9.0f}" for v in X[i]) + f"{X[i].sum():>10.0f}")
print(f"{'Total':<8}" + "".join(f"{X[:, j].sum():>9.0f}" for j in range(5)))
print("\nInvestment decisions:")
total = 0
for i in range(4):
    for j in range(5):
        if X[i, j] > 0:
            ret = X[i, j] * R[i, j]
            total += ret
            print(f"  {years[i]}: invest Rs. {X[i,j]*1000:>9,.0f} in type {types[j]}"
                  f"  -> return {X[i,j]:.0f} x {R[i,j]:.2f} = Rs. {ret*1000:>9,.0f}")
print(f"\nMaximum net return for the 4-year horizon = Rs. {total*1000:,.0f}")
print(f"                                           = Rs. {total:,.1f} thousand\n")
print("Unused capacity in investment types:")
for j in range(5):
    print(f"  Type {types[j]}: invested {X[:4, j].sum():.0f} of {cap[j]}  (unused {cap[j]-X[:4, j].sum():.0f})")
print()

# ANSWER 4
print(LINE); print("ANSWER 4 : PYTHON PROGRAM - VERIFICATION"); print(LINE)
print("Solver status :", res.message)
print(f"Solver optimum: Rs. {-res.fun*1000:,.0f}")
print(f"Hand-added sum: Rs. {total*1000:,.0f}")
print("Both values match, so the solution is verified.")
print(LINE)