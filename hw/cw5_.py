import numpy as np
from scipy.optimize import linprog


# TASK 1


# Maximize 50x1 + 30x2
# Convert to minimization by multiplying by -1

c1 = [-50, -30]  # negative for maximization

A1 = [
    [4, 3],
    [2, 1]
]

b1 = [100, 45]

bounds1 = [(0, None), (0, None)]

result1 = linprog(c1, A_ub=A1, b_ub=b1, bounds=bounds1)

print("Task 1 Solution:")
print("Tables:", result1.x[0])
print("Chairs:", result1.x[1])
print("Maximum Profit:", -result1.fun)



# TASK 2


# Maximize 40x1 + 25x2

c2 = [-40, -25]

A2 = [
    [200, 100]
]

b2 = [10000]

bounds2 = [(0, None), (0, None)]

result2 = linprog(c2, A_ub=A2, b_ub=b2, bounds=bounds2)

print("\nTask 2 Solution:")
print("Online ads:", result2.x[0])
print("Print ads:", result2.x[1])
print("Maximum Customers:", -result2.fun)



# TASK 3


# Minimize 90x1 + 108x2
# (6 hours × wage)

c3 = [90, 108]

# Constraints:
# x1 ≥ 4
# x2 ≥ 4

bounds3 = [(4, None), (4, None)]

result3 = linprog(c3, bounds=bounds3)

print("\nTask 3 Solution:")
print("Morning employees:", result3.x[0])
print("Evening employees:", result3.x[1])
print("Minimum Cost:", result3.fun)