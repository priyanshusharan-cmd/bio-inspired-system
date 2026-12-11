import math
import numpy as np
import matplotlib.pyplot as plt

# Research Paper: "Cuckoo Search via Levy Flights" (X.-S. Yang, S. Deb).
# Cuckoo Search is used to minimise the Sphere function in 5 dimensions.

np.random.seed(11)


# 1. Define objective function: Sphere function
#    f(x) = x1^2 + x2^2 + ... + xd^2,   Global minimum f(0) = 0
def objective(x):
    return np.sum(x ** 2)


# Levy flight step (Mantegna's algorithm)
def levy_flight(D, beta=1.5):
    sigma = (math.gamma(1 + beta) * math.sin(math.pi * beta / 2) /
             (math.gamma((1 + beta) / 2) * beta * 2 ** ((beta - 1) / 2))) ** (1 / beta)
    u = np.random.normal(0, sigma, D)
    v = np.random.normal(0, 1, D)
    return u / np.abs(v) ** (1 / beta)


# 2. Cuckoo Search
def cuckoo_search():

    # Initialize parameters
    n = 25              # Number of nests
    D = 5               # Dimensions
    T = 200             # Iterations
    pa = 0.25           # Probability of discovering alien eggs
    alpha = 0.1         # Step size scaling factor
    lower, upper = -10, 10

    # 3. Initialize nests randomly
    nests = np.random.uniform(lower, upper, (n, D))
    fitness = np.array([objective(x) for x in nests])
    best = nests[np.argmin(fitness)].copy()
    best_fitness = fitness.min()
    convergence = []

    # 4. Repeat for T iterations
    for t in range(1, T + 1):

        # a. Generate new solutions (cuckoos) by Levy flights
        for i in range(n):
            step = alpha * levy_flight(D) * (nests[i] - best)
            new = np.clip(nests[i] + step * np.random.randn(D), lower, upper)
            f_new = objective(new)

            # b. Replace the nest if the new egg (solution) is better
            if f_new < fitness[i]:
                nests[i], fitness[i] = new, f_new

        # c. Abandon a fraction pa of worse nests and build new ones
        discovered = np.random.rand(n, D) < pa
        p1, p2 = np.random.permutation(n), np.random.permutation(n)
        step = np.random.rand(n, 1) * (nests[p1] - nests[p2])
        new_nests = np.clip(nests + step * discovered, lower, upper)
        for i in range(n):
            f_new = objective(new_nests[i])
            if f_new < fitness[i]:
                nests[i], fitness[i] = new_nests[i], f_new

        # d. Keep the best solution
        if fitness.min() < best_fitness:
            best_fitness = fitness.min()
            best = nests[np.argmin(fitness)].copy()
        convergence.append(best_fitness)

        if t % 20 == 0 or t == 1:
            print(f"Iteration {t:3d} | Best f(x) = {best_fitness:.8f}")

    # 5. Output the best solution
    print("\nBest Nest (Solution) Found:")
    print("x =", ", ".join(f"{v:.6f}" for v in best))
    print(f"Minimum Function Value = {best_fitness:.10f}")

    plt.figure(figsize=(8, 5))
    plt.semilogy(range(1, T + 1), convergence, color="darkorange")
    plt.xlabel("Iteration")
    plt.ylabel("Best f(x) (log scale)")
    plt.title("Cuckoo Search Convergence on Sphere Function")
    plt.grid(True)
    plt.show()


# Execute program
cuckoo_search()
