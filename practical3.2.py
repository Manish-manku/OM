# Practical 3.2 - M/M/1 queue: telephone booth
lam = 1 / 10       # arrivals per minute (one every 10 min)
mu = 1 / 3         # service rate per minute (mean call 3 min)
rho = lam / mu

# (a) probability an arriving person has to wait = P(system busy) = rho
print(f"Traffic intensity rho              = {rho:.4f}")
print(f"(a) P(person has to wait)          = {rho:.4f}")

# (b) average length of non-empty queue  = L / (1 - P0) = 1 / (1 - rho)
L = rho / (1 - rho)
P0 = 1 - rho
Lne = L / (1 - P0)
print(f"(b) Avg. length of non-empty queue = {Lne:.4f}")

# (c) second booth justified when Wq >= 3 minutes
#     Wq = lam' / (mu (mu - lam'))  = 3   ->  solve for lam'
from sympy import symbols, Eq, solve, Rational
l = symbols('l', positive=True)
sol = solve(Eq(l / (Rational(1,3) * (Rational(1,3) - l)), 3), l)[0]
lam_new = float(sol)
print(f"(c) Required arrival rate lam'     = {lam_new:.4f} per min = {lam_new*60:.2f} per hour")
print(f"    Present arrival rate           = {lam:.4f} per min = {lam*60:.2f} per hour")
print(f"    Increase in arrival rate       = {lam_new-lam:.4f} per min = {(lam_new-lam)*60:.2f} per hour")
print(f"    Percentage increase            = {(lam_new-lam)/lam*100:.2f} %")

# (d) fraction of the day the phone is in use = rho
print(f"(d) Fraction of day phone in use   = {rho:.4f}  ({rho*24:.2f} hours out of 24)")