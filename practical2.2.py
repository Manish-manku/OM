# Practical 2.2 : Sequencing of 6 jobs on 2 machines (Johnson's rule)
from itertools import permutations
jobs = [1, 2, 3, 4, 5, 6]
m1 = {1: 5, 2: 9, 3: 4, 4: 7, 5: 8, 6: 6} # processing times on Machine I
m2 = {1: 7, 2: 4, 3: 8, 4: 3, 5: 9, 6: 5} # processing times on Machine II
def johnson(jobs, m1, m2):
 """Johnson's rule: smallest time on M1 -> place at the front,
 smallest time on M2 -> place at the back."""
 front, back, left = [], [], list(jobs)
 while left:
 j1 = min(left, key=lambda j: m1[j])
 j2 = min(left, key=lambda j: m2[j])
 if m1[j1] <= m2[j2]:
 front.append(j1); left.remove(j1)
 else:
 back.insert(0, j2); left.remove(j2)
 return front + back
def schedule(seq):
 """Return in/out times on both machines and the total elapsed time."""
 t1 = t2 = 0
 rows = []
 for j in seq:
 in1, out1 = t1, t1 + m1[j]
 in2 = max(out1, t2)
 out2 = in2 + m2[j]
 rows.append((j, in1, out1, in2, out2))
 t1, t2 = out1, out2
 return rows, t2
seq = johnson(jobs, m1, m2)
rows, total = schedule(seq)
print("Optimal sequence :", " -> ".join(map(str, seq)))
print("\nJob | M-I in out | M-II in out")
for j, a, b, c, d in rows:
 print(f"{j:>3} | {a:>7}{b:>5} | {c:>8}{d:>5}")
idle1 = total - rows[-1][2]
idle2 = rows[0][3] + sum(rows[k][3] - rows[k - 1][4] for k in range(1, len(rows)))
print(f"\nMinimum total elapsed time = {total} hours")
print(f"Idle time on Machine I = {idle1} hours")
print(f"Idle time on Machine II = {idle2} hours")
# ---- Verification : brute force over all 6! = 720 sequences ----
best = min(permutations(jobs), key=lambda s: schedule(s)[1])
print(f"\nBrute-force minimum over 720 sequences = {schedule(best)[1]} hours")
print("Johnson's result is optimal :", schedule(best)[1] == total)
