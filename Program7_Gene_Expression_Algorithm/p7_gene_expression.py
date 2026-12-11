import numpy as np
import matplotlib.pyplot as plt

# Research Paper: "Gene Expression Programming: A New Adaptive Algorithm for
# Solving Problems" (C. Ferreira). Each chromosome is a sequence of genes
# (bits). Gene expression translates the genes into real values (the
# "protein"), which are then evaluated on the objective function.

np.random.seed(9)


# 1. Define the problem: minimise f(x, y) = x^2 + y^2
#    Global minimum: f(0, 0) = 0
def objective(x):
    return np.sum(x ** 2)


# Gene expression: translate a binary gene sequence into real values
def express(chromosome, D, bits, lower, upper):
    values = []
    for d in range(D):
        gene = chromosome[d * bits:(d + 1) * bits]
        integer = int("".join(map(str, gene)), 2)
        values.append(lower + (upper - lower) * integer / (2 ** bits - 1))
    return np.array(values)


# 2. Gene Expression Algorithm
def gene_expression_algorithm():

    # Initialize parameters
    N = 40              # Population size
    D = 2               # Number of variables
    bits = 16           # Genes (bits) per variable
    T = 100             # Generations
    pc = 0.8            # Crossover rate
    pm = 0.02           # Mutation rate (per gene)
    lower, upper = -10, 10
    L = D * bits        # Chromosome length

    # 3. Generate random genetic sequences
    population = np.random.randint(0, 2, (N, L))
    best_chrom, best_value = None, np.inf
    convergence = []

    # 4. Repeat for T generations
    for gen in range(1, T + 1):

        # a. Gene expression and fitness evaluation
        solutions = [express(ch, D, bits, lower, upper) for ch in population]
        values = np.array([objective(s) for s in solutions])

        if values.min() < best_value:
            best_value = values.min()
            best_chrom = population[np.argmin(values)].copy()
        convergence.append(best_value)

        if gen % 10 == 0 or gen == 1:
            print(f"Generation {gen:3d} | Best f(x) = {best_value:.8f}")

        # b. Selection (tournament of size 3)
        def select():
            idx = np.random.choice(N, 3, replace=False)
            return population[idx[np.argmin(values[idx])]].copy()

        new_population = [best_chrom.copy()]          # Elitism
        while len(new_population) < N:
            p1, p2 = select(), select()

            # c. Crossover (single point)
            if np.random.rand() < pc:
                point = np.random.randint(1, L)
                p1[point:], p2[point:] = p2[point:].copy(), p1[point:].copy()

            # d. Mutation (flip genes)
            for child in (p1, p2):
                flip = np.random.rand(L) < pm
                child[flip] = 1 - child[flip]
                new_population.append(child)

        population = np.array(new_population[:N])

    # 5. Output the best solution
    best = express(best_chrom, D, bits, lower, upper)
    print("\nBest Chromosome (genes):")
    print("".join(map(str, best_chrom)))
    print(f"Expressed Solution: x = {best[0]:.6f}, y = {best[1]:.6f}")
    print(f"Minimum Function Value = {best_value:.10f}")

    plt.figure(figsize=(8, 5))
    plt.semilogy(range(1, T + 1), convergence, color="crimson")
    plt.xlabel("Generation")
    plt.ylabel("Best f(x) (log scale)")
    plt.title("Gene Expression Algorithm Convergence")
    plt.grid(True)
    plt.show()


# Execute program
gene_expression_algorithm()
