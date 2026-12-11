import numpy as np
import matplotlib.pyplot as plt

# Research Paper: "Particle Swarm Optimization" (J. Kennedy, R. Eberhart).
# PSO is used here to minimise Rastrigin's function, as in the observation.

np.random.seed(7)


# 1. Define objective function: Rastrigin's function
#    f(x, y) = 20 + x^2 + y^2 - 10(cos 2*pi*x + cos 2*pi*y)
#    Global minimum: f(0, 0) = 0
def objective(x):
    return 20 + np.sum(x**2 - 10 * np.cos(2 * np.pi * x))


# 2. Particle Swarm Optimization
def particle_swarm_optimization():

    # Initialize parameters
    N = 30              # Number of particles
    D = 2               # Dimensions
    T = 100             # Iterations
    w = 0.7             # Inertia weight
    c1 = 1.5            # Cognitive coefficient (personal best)
    c2 = 1.5            # Social coefficient (global best)
    lower, upper = -5.12, 5.12

    # 3. Initialize random positions and velocities
    positions = np.random.uniform(lower, upper, (N, D))
    velocities = np.random.uniform(-1, 1, (N, D))

    # 4. Evaluate fitness and set personal / global best
    fitness = np.array([objective(p) for p in positions])
    pbest = positions.copy()
    pbest_fitness = fitness.copy()
    g = np.argmin(pbest_fitness)
    gbest = pbest[g].copy()
    gbest_fitness = pbest_fitness[g]
    convergence = []

    # 5. Repeat for T iterations
    for t in range(1, T + 1):
        for i in range(N):
            r1, r2 = np.random.rand(D), np.random.rand(D)

            # a. Update velocity
            velocities[i] = (w * velocities[i]
                             + c1 * r1 * (pbest[i] - positions[i])
                             + c2 * r2 * (gbest - positions[i]))

            # b. Update position
            positions[i] = np.clip(positions[i] + velocities[i], lower, upper)

            # c. Evaluate new fitness
            f = objective(positions[i])

            # d. Update personal best
            if f < pbest_fitness[i]:
                pbest[i] = positions[i].copy()
                pbest_fitness[i] = f

                # e. Update global best
                if f < gbest_fitness:
                    gbest = positions[i].copy()
                    gbest_fitness = f

        convergence.append(gbest_fitness)
        if t % 10 == 0 or t == 1:
            print(f"Iteration {t:3d} | Global Best f(x) = {gbest_fitness:.6f}")

    # 6. Output the best solution
    print("\nOptimal Solution:")
    print(f"x = {gbest[0]:.6f}")
    print(f"y = {gbest[1]:.6f}")
    print(f"Minimum Function Value = {gbest_fitness:.6f}")

    plt.figure(figsize=(8, 5))
    plt.plot(range(1, T + 1), convergence, color="green")
    plt.xlabel("Iteration")
    plt.ylabel("Global Best f(x)")
    plt.title("PSO Convergence on Rastrigin Function")
    plt.grid(True)
    plt.show()


# Execute program
particle_swarm_optimization()
