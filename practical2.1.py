# Practical 2.1 : Two-person zero-sum game (A has 3 strategies, B has 2)
import numpy as np
from scipy.optimize import linprog
# Payoff matrix from A's point of view (+ve : A receives, -ve : A pays)
# B1 B2
payoff = np.array([[-1, 6], # A1
 [ 2, 4], # A2
[-2, -6]], # A3
 dtype=float)
rows = ["A1", "A2", "A3"]
cols = ["B1", "B2"]
print("Payoff matrix (A's gain):")
print(" " + " ".join(cols) + " Row min")
for i, r in enumerate(rows):
 print(f"{r} " + " ".join(f"{v:4.0f}" for v in payoff[i]) + f" {payoff[i].min():5.0f}")
print("Col max " + " ".join(f"{v:4.0f}" for v in payoff.max(axis=0)))
# ---- Step 1 : maximin / minimax (saddle point test) ----
row_min = payoff.min(axis=1)
col_max = payoff.max(axis=0)
maximin = row_min.max() # A's guaranteed gain
minimax = col_max.min() # B's guaranteed loss limit
print(f"\nMaximin (lower value) = {maximin:.0f} -> A plays {rows[row_min.argmax()]}")
print(f"Minimax (upper value) = {minimax:.0f} -> B plays {cols[col_max.argmin()]}")
if maximin == minimax:
 i, j = row_min.argmax(), col_max.argmin()
 print(f"\nSaddle point exists at ({rows[i]}, {cols[j]})")
 print(f"Value of the game V = {maximin:.0f} (A receives Rs. {maximin:.0f} from B per play)")
else:
 print("\nNo saddle point -> mixed strategies are needed")
# ---- Step 2 : verification by Linear Programming (works for any game) ----
m, n = payoff.shape
# Player A : maximise v s.t. sum_i x_i * a_ij >= v for every column j, sum x_i = 1
c = np.r_[np.zeros(m), -1] # minimise -v
A_ub = np.c_[-payoff.T, np.ones(n)] # v - sum x_i a_ij <= 0
res_A = linprog(c, A_ub=A_ub, b_ub=np.zeros(n),
 A_eq=[np.r_[np.ones(m), 0]], b_eq=[1],
 bounds=[(0, None)] * m + [(None, None)])
# Player B : minimise w s.t. sum_j y_j * a_ij <= w for every row i, sum y = 1
c = np.r_[np.zeros(n), 1]
A_ub = np.c_[payoff, -np.ones(m)] # sum y_j a_ij - w <= 0
res_B = linprog(c, A_ub=A_ub, b_ub=np.zeros(m),
 A_eq=[np.r_[np.ones(n), 0]], b_eq=[1],
 bounds=[(0, None)] * n + [(None, None)])
print("\nLP verification")
print("A's optimal mixed strategy :", {r: float(round(v, 4)) for r, v in zip(rows, res_A.x[:m])})
print("B's optimal mixed strategy :", {c_: float(round(v, 4)) for c_, v in zip(cols, res_B.x[:n])})
print(f"Value of the game (A's LP) = {res_A.x[-1]:.4f}")
print(f"Value of the game (B's LP) = {res_B.x[-1]:.4f}")
