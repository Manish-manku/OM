# Practical 3.1 - M/M/1 queue: reservation clerk
lam = 8            # arrivals per hour
mu = 12            # services per hour (5 min per customer)

rho = lam / mu
Lq = lam**2 / (mu * (mu - lam))          # avg. number waiting in queue
Wq = lam / (mu * (mu - lam))             # avg. waiting time in queue (hours)
print("---- Existing system ----")
print(f"Utilisation (rho)            = {rho:.4f}")
print(f"(a) Avg. customers waiting Lq = {Lq:.4f}")
print(f"(b) Avg. waiting time Wq      = {Wq:.4f} hr = {Wq*60:.2f} min")

# (c) New computer system: service time 3 min -> mu = 20/hr
mu_new = 60 / 3
Lq_new = lam**2 / (mu_new * (mu_new - lam))
Wq_new = lam / (mu_new * (mu_new - lam))
print("\n---- Proposed computer system ----")
print(f"mu_new                        = {mu_new:.0f} per hour")
print(f"Lq_new                        = {Lq_new:.4f}")
print(f"Wq_new                        = {Wq_new*60:.2f} min")

customers_per_day = lam * 8              # 8-hour working day
cost_per_min = 0.12                      # Rs per minute of waiting (12 paise)
cost_old = customers_per_day * Wq * 60 * cost_per_min
cost_new = customers_per_day * Wq_new * 60 * cost_per_min
print("\n---- Daily waiting cost (8-hour day) ----")
print(f"Customers per day             = {customers_per_day:.0f}")
print(f"Waiting cost, existing system = Rs {cost_old:.2f}")
print(f"Waiting cost, new system      = Rs {cost_new:.2f}")
print(f"Saving per day                = Rs {cost_old-cost_new:.2f}")