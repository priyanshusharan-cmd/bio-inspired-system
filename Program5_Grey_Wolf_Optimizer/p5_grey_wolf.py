import numpy as np
import matplotlib.pyplot as plt

# Research Paper: "Grey Wolf Optimizer Algorithm for Multi-Objective Optimal
# Power Flow". Here GWO solves the economic dispatch part of optimal power
# flow: share a demand of 850 MW among 3 generators so that the total fuel
# cost is minimum while all generator limits are respected.

np.random.seed(5)

# 1. Define the problem data (3-generator system)
#    Cost of generator i:  Ci(P) = a + b*P + c*P^2   ($/hr)
a = np.array([561.0, 310.0, 78.0])
b = np.array([7.92, 7.85, 7.97])
c = np.array([0.001562, 0.00194, 0.00482])
P_min = np.array([150.0, 100.0, 50.0])
P_max = np.array([600.0, 400.0, 200.0])
DEMAND = 850.0


# Each wolf holds P1 and P2; P3 is fixed by the power balance
# P1 + P2 + P3 = DEMAND, so the equality constraint is always satisfied.
def full_schedule(x):
    return np.array([x[0], x[1], DEMAND - x[0] - x[1]])


# Objective function = total fuel cost + penalty if P3 breaks its limits
def objective(x):
    P = full_schedule(x)
    cost = np.sum(a + b * P + c * P ** 2)
    violation = max(0, P_min[2] - P[2]) + max(0, P[2] - P_max[2])
    return cost + 1000 * violation


# 2. Grey Wolf Optimizer
def grey_wolf_optimizer():

    # Initialize parameters
    N = 30              # Number of wolves
    D = 2               # Decision variables (P1, P2)
    T = 200             # Iterations

    # 3. Initialize the wolf population
    wolves = np.random.uniform(P_min[:2], P_max[:2], (N, D))
    alpha, beta, delta = np.zeros(D), np.zeros(D), np.zeros(D)
    alpha_f = beta_f = delta_f = np.inf
    convergence = []

    # 4. Repeat for T iterations
    for t in range(1, T + 1):

        # a. Evaluate fitness and identify alpha, beta, delta wolves
        for i in range(N):
            f = objective(wolves[i])
            if f < alpha_f:
                delta, delta_f = beta.copy(), beta_f
                beta, beta_f = alpha.copy(), alpha_f
                alpha, alpha_f = wolves[i].copy(), f
            elif f < beta_f:
                delta, delta_f = beta.copy(), beta_f
                beta, beta_f = wolves[i].copy(), f
            elif f < delta_f:
                delta, delta_f = wolves[i].copy(), f

        # b. 'a' decreases linearly from 2 to 0
        a_param = 2 - 2 * (t - 1) / T

        # c. Update position of each wolf
        for i in range(N):
            X = []
            for leader in (alpha, beta, delta):
                r1, r2 = np.random.rand(D), np.random.rand(D)
                A = 2 * a_param * r1 - a_param        # A = 2a.r1 - a
                C = 2 * r2                            # C = 2.r2
                D_dist = abs(C * leader - wolves[i])  # D = |C.Xp - X|
                X.append(leader - A * D_dist)         # X = Xp - A.D
            wolves[i] = np.clip(sum(X) / 3, P_min[:2], P_max[:2])   # X(t+1) = (X1+X2+X3)/3

        convergence.append(alpha_f)
        if t % 20 == 0 or t == 1:
            print(f"Iteration {t:3d} | Best Cost = {alpha_f:.4f} $/hr")

    # 5. Output the best solution (alpha wolf)
    best = full_schedule(alpha)
    print("\nOptimal Generator Schedule:")
    for i in range(3):
        print(f"Generator {i + 1}: P{i + 1} = {best[i]:.4f} MW")
    print(f"Total Generation = {np.sum(best):.4f} MW (Demand = {DEMAND} MW)")
    print(f"Minimum Fuel Cost = {np.sum(a + b * best + c * best ** 2):.4f} $/hr")

    plt.figure(figsize=(8, 5))
    plt.plot(range(1, T + 1), convergence, color="brown")
    plt.xlabel("Iteration")
    plt.ylabel("Best Fuel Cost ($/hr)")
    plt.title("GWO Convergence for Economic Dispatch")
    plt.grid(True)
    plt.show()

    plt.figure(figsize=(7, 5))
    plt.bar(["G1", "G2", "G3"], best, color="steelblue")
    plt.ylabel("Power Output (MW)")
    plt.title("Optimal Power Output of Each Generator")
    plt.grid(axis="y")
    plt.show()


# Execute program
grey_wolf_optimizer()
