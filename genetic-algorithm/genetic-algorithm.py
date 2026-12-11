import numpy as np
import matplotlib.pyplot as plt

# Research Paper: "Genetic Algorithm - an Approach to Solve Global
# Optimization Problems" (P. Bajpai, M. Kumar). The paper tests the GA on
# Rastrigin's function, which has many local minima and one global minimum.

np.random.seed(42)


# 1. Define the problem: Rastrigin's function (2 variables)
#    f(x, y) = 20 + x^2 + y^2 - 10(cos 2*pi*x + cos 2*pi*y)
#    Global minimum: f(0, 0) = 0
def rastrigin(x):
    return 20 + np.sum(x**2 - 10 * np.cos(2 * np.pi * x))


# GA minimises f, so fitness = 1 / (1 + f)  (higher fitness = better)
def fitness_value(x):
    return 1.0 / (1.0 + rastrigin(x))


# Selection operator (Roulette Wheel Selection)
def roulette_selection(population, fitness):
    probs = fitness / np.sum(fitness)
    index = np.random.choice(len(population), p=probs)
    return population[index].copy()


# Crossover operator (Arithmetic Crossover)
def crossover(parent1, parent2, pc):
    if np.random.rand() < pc:
        alpha = np.random.rand()
        child1 = alpha * parent1 + (1 - alpha) * parent2
        child2 = alpha * parent2 + (1 - alpha) * parent1
        return child1, child2
    return parent1.copy(), parent2.copy()


# Mutation operator (Gaussian Mutation)
def mutation(child, pm, lower, upper):
    for i in range(len(child)):
        if np.random.rand() < pm:
            child[i] += np.random.normal(0, 0.5)
    return np.clip(child, lower, upper)


# 2. Genetic Algorithm
def genetic_algorithm():

    # Initialize parameters
    N = 50              # Population size
    D = 2               # Number of variables
    T = 100             # Number of generations
    pc = 0.8            # Crossover probability
    pm = 0.1            # Mutation probability
    lower, upper = -5.12, 5.12

    # 3. Generate random initial population
    population = np.random.uniform(lower, upper, (N, D))

    # 4. Evaluate fitness of each individual
    fitness = np.array([fitness_value(ind) for ind in population])

    best_index = np.argmax(fitness)
    best_solution = population[best_index].copy()
    best_value = rastrigin(best_solution)
    convergence = []

    # 5. Repeat for T generations
    for gen in range(1, T + 1):
        new_population = [best_solution.copy()]      # Elitism

        while len(new_population) < N:
            # a. Selection
            parent1 = roulette_selection(population, fitness)
            parent2 = roulette_selection(population, fitness)
            # b. Crossover
            child1, child2 = crossover(parent1, parent2, pc)
            # c. Mutation
            child1 = mutation(child1, pm, lower, upper)
            child2 = mutation(child2, pm, lower, upper)
            new_population.extend([child1, child2])

        # d. Replacement
        population = np.array(new_population[:N])
        fitness = np.array([fitness_value(ind) for ind in population])

        # e. Track the best solution
        current = np.argmax(fitness)
        if rastrigin(population[current]) < best_value:
            best_solution = population[current].copy()
            best_value = rastrigin(best_solution)
        convergence.append(best_value)

        if gen % 10 == 0 or gen == 1:
            print(f"Generation {gen:3d} | Best f(x) = {best_value:.6f}")

    # 6. Output the best solution
    print("\nOptimal Solution Found:")
    print(f"x = {best_solution[0]:.6f}")
    print(f"y = {best_solution[1]:.6f}")
    print(f"Minimum value of Rastrigin function = {best_value:.6f}")

    plt.figure(figsize=(8, 5))
    plt.plot(range(1, T + 1), convergence, color="blue")
    plt.xlabel("Generation")
    plt.ylabel("Best Fitness f(x)")
    plt.title("Genetic Algorithm on Rastrigin Function")
    plt.grid(True)
    plt.show()


# Execute program
genetic_algorithm()
