# Practical 3.3 - EOQ model with back-ordering (planned shortages)
from math import sqrt

D  = 10000          # annual demand (units)
Co = 10             # ordering cost per order (Rs)
P  = 20             # price per unit (Rs)
Ch = 0.20 * P       # carrying cost per unit per year = Rs 4
Cs = 0.25 * P       # back-order cost per unit per year = Rs 5

# (a) optimum lot size with back-ordering
Q = sqrt(2 * D * Co / Ch * (Ch + Cs) / Cs)
# (b) quantity to be back-ordered
S = Q * Ch / (Ch + Cs)
# (c) maximum inventory
Imax = Q - S
print(f"Ch = Rs {Ch:.2f}/unit/yr, Cs = Rs {Cs:.2f}/unit/yr")
print(f"(a) Optimum order quantity Q*   = {Q:.2f} units")
print(f"(b) Back-order quantity S*      = {S:.2f} units")
print(f"(c) Maximum inventory Imax      = {Imax:.2f} units")

# (d) cost comparison (ordering + carrying + shortage cost)
TC_back = sqrt(2 * D * Co * Ch * Cs / (Ch + Cs))
Q0 = sqrt(2 * D * Co / Ch)              # ordinary EOQ (no back-order)
TC_no = sqrt(2 * D * Co * Ch)
print(f"\nOrdinary EOQ (no back-order)    = {Q0:.2f} units")
print(f"Annual cost without back-order  = Rs {TC_no:.2f}")
print(f"Annual cost with back-order     = Rs {TC_back:.2f}")
print(f"(d) Annual saving               = Rs {TC_no-TC_back:.2f}")
print("Recommend back-ordering:", TC_back < TC_no)