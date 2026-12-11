import numpy as np
import matplotlib.pyplot as plt

# Research Paper: "Ant Colony System: A Cooperative Learning Approach to the
# Traveling Salesman Problem" (M. Dorigo, L. M. Gambardella).

np.random.seed(3)

# 1. Define the problem: coordinates of 10 cities
cities = np.array([
    [0, 0], [2, 6], [5, 2], [6, 6], [8, 3],
    [1, 3], [7, 9], [3, 8], [9, 6], [4, 4]
])
n = len(cities)

# Distance matrix between every pair of cities
distance = np.sqrt(((cities[:, None, :] - cities[None, :, :]) ** 2).sum(axis=2))
np.fill_diagonal(distance, np.inf)


def route_length(route):
    return sum(distance[route[i], route[(i + 1) % n]] for i in range(n))


# 2. Ant Colony Optimization
def ant_colony_optimization():

    # Initialize parameters
    num_ants = 10       # Number of ants
    T = 100             # Number of iterations
    alpha = 1.0         # Importance of pheromone
    beta = 5.0          # Importance of heuristic (1 / distance)
    rho = 0.5           # Pheromone evaporation rate
    Q = 100             # Pheromone deposit constant

    pheromone = np.ones((n, n))         # Initial pheromone on every edge
    heuristic = 1 / distance            # Visibility = 1 / distance

    best_route, best_length = None, np.inf
    convergence = []

    # 3. Repeat for T iterations
    for t in range(1, T + 1):
        routes = []

        # a. Each ant constructs a complete route
        for ant in range(num_ants):
            route = [np.random.randint(n)]
            while len(route) < n:
                current = route[-1]
                unvisited = [c for c in range(n) if c not in route]
                # Transition probability  P = (tau^alpha * eta^beta) / sum
                weights = np.array([(pheromone[current, j] ** alpha) *
                                    (heuristic[current, j] ** beta)
                                    for j in unvisited])
                probs = weights / weights.sum()
                route.append(np.random.choice(unvisited, p=probs))
            routes.append(route)

        # b. Pheromone evaporation
        pheromone *= (1 - rho)

        # c. Pheromone deposit (shorter routes deposit more pheromone)
        for route in routes:
            L = route_length(route)
            for i in range(n):
                a, b = route[i], route[(i + 1) % n]
                pheromone[a, b] += Q / L
                pheromone[b, a] += Q / L
            # d. Update the best route
            if L < best_length:
                best_route, best_length = route, L

        convergence.append(best_length)
        if t % 10 == 0 or t == 1:
            print(f"Iteration {t:3d} | Best Route Length = {best_length:.4f}")

    # 4. Output the shortest route
    tour = best_route + [best_route[0]]
    print("\nBest Route Found:", " -> ".join(str(c) for c in tour))
    print(f"Shortest Distance = {best_length:.4f}")

    # Plot the best route
    plt.figure(figsize=(7, 6))
    plt.plot(cities[tour, 0], cities[tour, 1], "o-", color="red")
    for i, (x, y) in enumerate(cities):
        plt.text(x + 0.15, y + 0.15, str(i), fontsize=11)
    plt.title(f"ACO Best TSP Route (Length = {best_length:.2f})")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.show()

    # Plot convergence
    plt.figure(figsize=(8, 5))
    plt.plot(range(1, T + 1), convergence, color="purple")
    plt.xlabel("Iteration")
    plt.ylabel("Best Route Length")
    plt.title("ACO Convergence")
    plt.grid(True)
    plt.show()


# Execute program
ant_colony_optimization()
