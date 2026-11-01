import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import linprog

LINE = "=" * 70

# ======================================================================
# ANSWER 1 : FORMULATION OF THE LINEAR PROGRAMMING PROBLEM
# ======================================================================
price  = {"Deluxe": 10000, "Standard": 7000, "Economy": 6500}
hotel  = {"Deluxe": 3000,  "Standard": 2200, "Economy": 1900}
meals  = {"Deluxe": 4750,  "Standard": 2500, "Economy": 2200}
profit = {k: price[k] - hotel[k] - meals[k] for k in price}
AIRCRAFT_FEE = 200000

print(LINE)
print("ANSWER 1 : FORMULATION OF THE LP PROBLEM")
print(LINE)
print("Decision variables:")
print("  X\u2081 = number of Deluxe packages")
print("  X\u2082 = number of Standard packages")
print("  X\u2083 = number of Economy packages\n")

print("Profit per package = Price - Hotel cost - Meals & other expenses")
for k in price:
    print(f"  {k:<9}: {price[k]:>6,} - {hotel[k]:>5,} - {meals[k]:>5,} = Rs. {profit[k]:,}")

print("\nObjective function:")
print(f"  Maximize Z = {profit['Deluxe']}X\u2081 + {profit['Standard']}X\u2082 "
      f"+ {profit['Economy']}X\u2083 - {AIRCRAFT_FEE:,}")

print("\nSubject to the constraints:")
print("  X\u2081 + X\u2082 + X\u2083 = 200      (total packages)")
print("  (a) X\u2081 >= 20            (at least 10% Deluxe)")
print("  (b) X\u2082 >= 70            (at least 35% Standard)")
print("      X\u2082 <= 140           (at most 70% Standard)")
print("  (c) X\u2083 >= 60            (at least 30% Economy)")
print("  (d) X\u2081 <= 60            (aircraft limit on Deluxe)")
print("  (e) X\u2081 + X\u2082 >= 120      (hotel requirement)")
print("      X\u2081, X\u2082, X\u2083 >= 0\n")

# ======================================================================
# ANSWER 2 : RESTATED PROBLEM IN TWO DECISION VARIABLES
# ======================================================================
print(LINE)
print("ANSWER 2 : RESTATED LP PROBLEM IN TWO VARIABLES")
print(LINE)
print("Since 200 packages are sold:  X\u2083 = 200 - X\u2081 - X\u2082\n")
print("Substituting in Z:")
print("  Z = 2250X\u2081 + 2300X\u2082 + 2400(200 - X\u2081 - X\u2082) - 200000")
print("  Z = 280000 - 150X\u2081 - 100X\u2082\n")
print("Restated problem:")
print("  Maximize Z = 280000 - 150X\u2081 - 100X\u2082")
print("  (same as minimizing 150X\u2081 + 100X\u2082)\n")
print("Subject to:")
print("  X\u2081 + X\u2082 <= 140         (from X\u2083 >= 60)")
print("  X\u2081 + X\u2082 >= 120         (hotel requirement)")
print("  20 <= X\u2081 <= 60")
print("  X\u2082 >= 70")
print("  (X\u2082 <= 140 is redundant)\n")

# ======================================================================
# ANSWER 3 : GRAPHICAL SOLUTION AND INTERPRETATION
# ======================================================================
print(LINE)
print("ANSWER 3 : GRAPHICAL SOLUTION")
print(LINE)

corners = [(20, 100), (20, 120), (60, 80), (60, 70), (50, 70)]

print("Corner points of the feasible region:\n")
print(f"{'Corner (X\u2081, X\u2082)':<18}{'X\u2083':<8}{'Z = 280000-150X\u2081-100X\u2082':<26}")
print("-" * 52)
best = None
for (a, b) in corners:
    z = 280000 - 150 * a - 100 * b
    if best is None or z > best[2]:
        best = (a, b, z)
for (a, b) in corners:
    z = 280000 - 150 * a - 100 * b
    mark = "  <-- OPTIMUM" if (a, b) == best[:2] else ""
    print(f"({a}, {b})".ljust(18) + f"{200 - a - b:<8}" + f"Rs. {z:,}".ljust(26) + mark)

bx, by, bz = best
print(f"\nOptimum solution:")
print(f"  Deluxe   (X\u2081) = {bx}")
print(f"  Standard (X\u2082) = {by}")
print(f"  Economy  (X\u2083) = {200 - bx - by}")
print(f"  Maximum profit Z = Rs. {bz:,}")

print("\nInterpretation:")
print(f"  * Offer {bx} Deluxe, {by} Standard and {200 - bx - by} Economy packages.")
print("  * Deluxe is the least profitable, so it is kept at its minimum (20).")
print("  * Economy is the most profitable, but the hotel condition")
print("    (X\u2081 + X\u2082 >= 120) limits it to 80.")
print("  * Binding constraints: X\u2081 >= 20 and X\u2081 + X\u2082 >= 120.")
print("  * Each extra Deluxe package above the minimum reduces profit by Rs. 150,")
print("    and each extra Standard package by Rs. 100.\n")

# ======================================================================
# ANSWER 4 : PYTHON PROGRAM (SOLVER CHECK)
# ======================================================================
print(LINE)
print("ANSWER 4 : PYTHON PROGRAM - SOLVER VERIFICATION")
print(LINE)

# --- 3-variable LP ---
c = [-2250, -2300, -2400]            # negated because linprog minimizes
A_ub = [[-1, 0, 0],                  # X1 >= 20
        [0, -1, 0],                  # X2 >= 70
        [0, 1, 0],                   # X2 <= 140
        [0, 0, -1],                  # X3 >= 60
        [1, 0, 0],                   # X1 <= 60
        [-1, -1, 0]]                 # X1 + X2 >= 120
b_ub = [-20, -70, 140, -60, 60, -120]
res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=[[1, 1, 1]], b_eq=[200],
              bounds=[(0, None)] * 3, method="highs")
x1, x2, x3 = res.x
print("Original 3-variable LP:")
print(f"  Deluxe = {x1:.0f}, Standard = {x2:.0f}, Economy = {x3:.0f}")
print(f"  Maximum profit = Rs. {-res.fun - AIRCRAFT_FEE:,.0f}\n")

# --- 2-variable LP ---
res2 = linprog([150, 100], A_ub=[[1, 1], [-1, -1]], b_ub=[140, -120],
               bounds=[(20, 60), (70, 140)], method="highs")
x1_2, x2_2 = res2.x
print("Restated 2-variable LP:")
print(f"  X\u2081 = {x1_2:.0f}, X\u2082 = {x2_2:.0f}, X\u2083 = {200 - x1_2 - x2_2:.0f}")
print(f"  Maximum profit = Rs. {280000 - res2.fun:,.0f}\n")
print("Both methods give the same answer, so the result is verified.")
print(LINE)

# --- Graph ---
x = np.linspace(0, 160, 400)
plt.figure(figsize=(9, 7))
plt.plot(x, 140 - x, label="X\u2081 + X\u2082 = 140  (X\u2083 >= 60)")
plt.plot(x, 120 - x, label="X\u2081 + X\u2082 = 120  (hotel)")
plt.axvline(20, color="g", ls="--", label="X\u2081 = 20")
plt.axvline(60, color="r", ls="--", label="X\u2081 = 60")
plt.axhline(70, color="m", ls="--", label="X\u2082 = 70")

X, Y = np.meshgrid(np.linspace(0, 160, 800), np.linspace(0, 160, 800))
feas = ((X >= 20) & (X <= 60) & (Y >= 70) & (Y <= 140) &
        (X + Y >= 120) & (X + Y <= 140))
plt.imshow(feas, extent=(0, 160, 0, 160), origin="lower",
           cmap="Blues", alpha=0.3, aspect="auto")

for (a, b) in corners:
    z = 280000 - 150 * a - 100 * b
    plt.plot(a, b, "ko")
    plt.annotate(f"({a},{b})\nZ={z:,}", (a, b),
                 textcoords="offset points", xytext=(6, 6), fontsize=8)

plt.plot(bx, by, "r*", markersize=18, label=f"Optimum ({bx},{by})")
plt.xlim(0, 100); plt.ylim(40, 150)
plt.xlabel("X\u2081 (Deluxe)"); plt.ylabel("X\u2082 (Standard)")
plt.title("Graphical Solution: Feasible Region and Optimum")
plt.legend(fontsize=8); plt.grid(alpha=0.3)
plt.show()