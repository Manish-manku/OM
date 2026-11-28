# Practical 3.4 - EOQ with quantity discount
from math import sqrt

orders, size = 8, 200
D  = orders * size            # annual demand = 1600 units
Co = 500                      # ordering cost per order (Rs)
P  = 400                      # price per unit (Rs)
i  = 0.40                     # carrying cost as fraction of inventory value
disc = 0.10                   # 10 % discount if Q >= 500

def total_cost(Q, price):
    Ch = i * price
    purchase = D * price
    ordering = D / Q * Co
    carrying = Q / 2 * Ch
    return purchase, ordering, carrying, purchase + ordering + carrying

print(f"Annual demand D = {D} units")
print(f"EOQ at Rs 400   = {sqrt(2*D*Co/(i*P)):.2f} units")
P_d = P * (1 - disc)
print(f"EOQ at Rs {P_d:.0f}   = {sqrt(2*D*Co/(i*P_d)):.2f} units (< 500, so Q = 500 is the best discounted choice)\n")

policies = {"Last year's policy (Q = 200, Rs 400)": (200, P),
            "Pure EOQ (Q = 100, Rs 400)":           (100, P),
            "Manager's decision (Q = 500, Rs 360)": (500, P_d)}
print(f"{'Policy':40s}{'Purchase':>12s}{'Ordering':>10s}{'Carrying':>10s}{'Total':>12s}")
res = {}
for name, (Q, pr) in policies.items():
    p, o, c, t = total_cost(Q, pr)
    res[name] = t
    print(f"{name:40s}{p:12,.0f}{o:10,.0f}{c:10,.0f}{t:12,.0f}")

old = res["Last year's policy (Q = 200, Rs 400)"]
new = res["Manager's decision (Q = 500, Rs 360)"]
print(f"\nSaving per year vs last year's policy = Rs {old-new:,.0f}  ({(old-new)/old*100:.2f} %)")
print("Decision justified:", new < old)