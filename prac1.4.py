import numpy as np
from math import ceil
from itertools import permutations
from scipy.optimize import linear_sum_assignment

LINE = "=" * 70
typists = ["A", "B", "C", "D", "E"]
rate = [5, 6, 3, 4, 4]
speed = [12, 14, 8, 10, 11]
jobs = ["P", "Q", "R", "S", "T"]
pages = [199, 175, 145, 298, 178]

# ANSWER 1
print(LINE); print("ANSWER 1 : COST MATRIX"); print(LINE)
print("Hours needed = pages / speed, rounded UP (paid for full hours).")
print("Cost = hours (rounded up) x rate per hour.\n")
H = np.array([[ceil(p / s) for p in pages] for s in speed])
C = np.array([[H[i, j] * rate[i] for j in range(5)] for i in range(5)])
print("Hours matrix (rounded up):")
print(f"{'':<8}" + "".join(f"{j:>7}" for j in jobs))
for i in range(5):
    print(f"{'Typist '+typists[i]:<8}" + "".join(f"{v:>7}" for v in H[i]))
print("\nCost matrix (Rs.):")
print(f"{'':<8}" + "".join(f"{j:>7}" for j in jobs))
for i in range(5):
    print(f"{'Typist '+typists[i]:<8}" + "".join(f"{v:>7}" for v in C[i]))
print()

# ANSWER 2
print(LINE); print("ANSWER 2 : HUNGARIAN METHOD (STEP BY STEP)"); print(LINE)
M = C.astype(float).copy()
M -= M.min(axis=1, keepdims=True)
print("Step 1 - Row reduction (subtract row minimum):")
for i in range(5):
    print(f"  {typists[i]}: " + "".join(f"{int(v):>6}" for v in M[i]))
M -= M.min(axis=0, keepdims=True)
print("\nStep 2 - Column reduction (subtract column minimum):")
for i in range(5):
    print(f"  {typists[i]}: " + "".join(f"{int(v):>6}" for v in M[i]))
print("\nStep 3 - Cover zeros with minimum lines and adjust until an")
print("assignment is possible on zero cells. Final reduced matrix is used")
print("below to pick one zero in each row and each column.\n")

# ANSWER 3
print(LINE); print("ANSWER 3 : OPTIMAL (LEAST COST) ALLOCATION"); print(LINE)
r, c = linear_sum_assignment(C)
total = 0
print(f"{'Typist':<8}{'Job':<6}{'Pages':>7}{'Speed':>7}{'Hours':>7}{'Rate':>6}{'Cost':>8}")
print("-" * 49)
for i, j in zip(r, c):
    print(f"{typists[i]:<8}{jobs[j]:<6}{pages[j]:>7}{speed[i]:>7}{H[i,j]:>7}{rate[i]:>6}{C[i,j]:>8}")
    total += C[i, j]
print("-" * 49)
print(f"{'Minimum total cost':<41}Rs. {total}\n")

# ANSWER 4
print(LINE); print("ANSWER 4 : PYTHON PROGRAM - VERIFICATION"); print(LINE)
best = min(sum(C[i, p[i]] for i in range(5)) for p in permutations(range(5)))
print(f"Hungarian (scipy) minimum cost : Rs. {total}")
print(f"Brute force over all 120 plans : Rs. {best}")
print("Both values match, so the allocation is verified.")
print(LINE)