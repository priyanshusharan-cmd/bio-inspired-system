import numpy as np
import matplotlib.pyplot as plt

# Reference: "Cellular Genetic Algorithms" (E. Alba, B. Dorronsoro).
# Each cell of a 10 x 10 grid holds one candidate solution. All cells are
# updated in parallel (synchronously) using only their neighbours.

np.random.seed(21)


# 1. Define the problem: minimise f(x, y) = x^2 + y^2
#    Global minimum: f(0, 0) = 0
def objective(x):
    return np.sum(x ** 2, axis=-1)


# 2. Parallel Cellular Algorithm
def parallel_cellular_algorithm():

    # Initialize parameters
    G = 10              # Grid size (G x G cells)
    D = 2               # Variables per cell
    T = 100             # Iterations
    lower, upper = -10, 10
    mutation_rate = 0.1

    # 3. Initialize the cell population with random positions
    grid = np.random.uniform(lower, upper, (G, G, D))
    convergence = []

    # Moore neighbourhood: the 8 surrounding cells (grid wraps around)
    shifts = [(-1, -1), (-1, 0), (-1, 1), (0, -1),
              (0, 1), (1, -1), (1, 0), (1, 1)]

    # 4. Repeat for T iterations
    for t in range(1, T + 1):

        # a. Evaluate fitness of every cell
        fitness = objective(grid)

        # b. Find the best neighbour of every cell (all cells at once)
        best_nb = grid.copy()
        best_nb_fit = np.full((G, G), np.inf)
        for dx, dy in shifts:
            nb = np.roll(np.roll(grid, dx, axis=0), dy, axis=1)
            nb_fit = np.roll(np.roll(fitness, dx, axis=0), dy, axis=1)
            better = nb_fit < best_nb_fit
            best_nb[better] = nb[better]
            best_nb_fit[better] = nb_fit[better]

        # c. Update state: move each cell towards its best neighbour
        r = np.random.rand(G, G, 1)
        new_grid = grid + r * (best_nb - grid)
        mutate = np.random.rand(G, G, 1) < mutation_rate
        new_grid += mutate * np.random.normal(0, 0.5, (G, G, D))
        new_grid = np.clip(new_grid, lower, upper)

        # d. Keep the new state only if it is better (synchronous update)
        improved = objective(new_grid) < fitness
        grid[improved] = new_grid[improved]

        best_value = objective(grid).min()
        convergence.append(best_value)
        if t % 10 == 0 or t == 1:
            print(f"Iteration {t:3d} | Best f(x) = {best_value:.4e}")

    # 5. Output the best solution
    fitness = objective(grid)
    i, j = np.unravel_index(np.argmin(fitness), fitness.shape)
    print(f"\nBest Cell Position = ({i}, {j})")
    print(f"x = {grid[i, j, 0]:.4e}, y = {grid[i, j, 1]:.4e}")
    print(f"Minimum Function Value = {fitness[i, j]:.4e}")

    plt.figure(figsize=(8, 5))
    plt.semilogy(range(1, T + 1), convergence, color="teal")
    plt.xlabel("Iteration")
    plt.ylabel("Best f(x) (log scale)")
    plt.title("Parallel Cellular Algorithm Convergence")
    plt.grid(True)
    plt.show()


# Execute program
parallel_cellular_algorithm()
