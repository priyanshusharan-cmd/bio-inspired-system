<div align="center">

# 🧬 Bio Inspired Systems Lab

### 23CS5BSBIS · B.M.S. College of Engineering

*Seven nature-inspired optimization algorithms, implemented from scratch in Python*

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**Priyanshu Sharan** · 1WA24CS223 · 5th Semester, Section O · Department of CSE

</div>

---

📄 **[View the complete Lab Record (PDF)](record.pdf)**

---

## 📚 Experiments

| | Algorithm | Inspired by | Problem solved | Result |
|:-:|---|---|---|---|
| 🧬 | [**Genetic Algorithm**](Genetic_Algorithm) | Natural selection | Minimise Rastrigin's function | f = 0.000002 |
| 🐦 | [**Particle Swarm Optimization**](Particle_Swarm_Optimization) | Bird flocking | Minimise Rastrigin's function | f ≈ 0 |
| 🐜 | [**Ant Colony Optimization**](Ant_Colony_Optimization_TSP) | Ant foraging trails | Travelling Salesman (10 cities) | Route = 33.06 |
| 🥚 | [**Cuckoo Search**](Cuckoo_Search) | Cuckoo brood parasitism | Minimise Sphere function (5-D) | f = 1.6 × 10⁻⁸ |
| 🐺 | [**Grey Wolf Optimizer**](Grey_Wolf_Optimizer) | Wolf pack hunting | Power economic dispatch (850 MW) | 8194.36 $/hr |
| 🔬 | [**Parallel Cellular Algorithm**](Parallel_Cellular_Algorithm) | Biological cells | Minimise x² + y² on a 10×10 grid | f ≈ 1.4 × 10⁻⁴¹ |
| 🧪 | [**Gene Expression Algorithm**](Gene_Expression_Algorithm) | DNA → protein expression | Minimise x² + y² with binary genes | f = 4.7 × 10⁻⁸ |

---

## 🔍 Highlights

<table>
<tr>
<td width="50%" align="center">

**🐜 Ant Colony Optimization: best TSP route**

<img src="Ant_Colony_Optimization_TSP/output/best_route.png" width="100%">

</td>
<td width="50%" align="center">

**🐺 Grey Wolf Optimizer: optimal generator output**

<img src="Grey_Wolf_Optimizer/output/generator_output.png" width="100%">

</td>
</tr>
<tr>
<td width="50%" align="center">

**🧬 Genetic Algorithm: convergence**

<img src="Genetic_Algorithm/output/convergence.png" width="100%">

</td>
<td width="50%" align="center">

**🥚 Cuckoo Search: convergence**

<img src="Cuckoo_Search/output/convergence.png" width="100%">

</td>
</tr>
</table>

---

## 🧠 How each algorithm works

<details>
<summary><b>🧬 Genetic Algorithm</b></summary>

<br>

A population of candidate solutions evolves over generations. The fittest are chosen by **roulette-wheel selection**, combined by **arithmetic crossover**, and varied by **Gaussian mutation**. Elitism keeps the best solution in every generation.

- **Objective:** Rastrigin's function, f(x, y) = 20 + x² + y² − 10(cos 2πx + cos 2πy)
- **Result:** x = 0.000080, y = 0.000051, f = 0.000002 (global minimum is 0 at the origin)

</details>

<details>
<summary><b>🐦 Particle Swarm Optimization</b></summary>

<br>

Each particle moves through the search space, pulled towards its own best position (**pbest**) and the swarm's best position (**gbest**).

`v = w·v + c₁·r₁·(pbest − x) + c₂·r₂·(gbest − x)`

- **Objective:** Rastrigin's function
- **Result:** reaches f ≈ 0 by iteration 70

</details>

<details>
<summary><b>🐜 Ant Colony Optimization</b></summary>

<br>

Ants build tours city by city, choosing the next city with probability ∝ τᵅ · ηᵝ (pheromone × 1/distance). Pheromone **evaporates** every iteration and shorter tours **deposit more**, so good paths get reinforced.

- **Problem:** 10-city Travelling Salesman Problem
- **Result:** 9 → 2 → 4 → 8 → 3 → 6 → 7 → 1 → 5 → 0 → 9, length **33.0635**

</details>

<details>
<summary><b>🥚 Cuckoo Search</b></summary>

<br>

Each nest holds a solution. New solutions (cuckoo eggs) come from **Lévy flights**, which mix many small steps with occasional long jumps. A fraction **pa = 0.25** of the worst nests is abandoned and rebuilt every iteration.

- **Objective:** Sphere function in 5 dimensions
- **Result:** f = 0.0000000156

</details>

<details>
<summary><b>🐺 Grey Wolf Optimizer</b></summary>

<br>

The three best wolves, **alpha, beta and delta**, lead the pack. Every other wolf moves to the average of three positions guided by them, while the coefficient *a* drops from 2 to 0, shifting the search from exploring to exploiting.

- **Problem:** split an 850 MW demand across 3 generators at minimum fuel cost
- **Result:** P₁ = 393.28 MW, P₂ = 334.54 MW, P₃ = 122.18 MW, cost **8194.36 $/hr**, matching the known optimum

</details>

<details>
<summary><b>🔬 Parallel Cellular Algorithm</b></summary>

<br>

A 10 × 10 grid of cells, each holding a solution. In every step **all cells update at once**: each moves towards the best of its 8 neighbours (Moore neighbourhood), so good solutions spread across the grid.

- **Objective:** f(x, y) = x² + y²
- **Result:** f = 1.42 × 10⁻⁴¹

</details>

<details>
<summary><b>🧪 Gene Expression Algorithm</b></summary>

<br>

Each chromosome is a sequence of **binary genes** (16 per variable). **Gene expression** translates the genes into real values, which are then scored. Tournament selection, single-point crossover and bit-flip mutation evolve the population.

- **Objective:** f(x, y) = x² + y²
- **Result:** x = 0.000153, y = −0.000153, f = 0.0000000466

</details>

---

## 📁 Repository structure

```
bio-inspired-system/
├── Genetic_Algorithm/
│   ├── genetic_algorithm.py
│   └── output/            → output.txt, convergence.png
├── Particle_Swarm_Optimization/
├── Ant_Colony_Optimization_TSP/
├── Cuckoo_Search/
├── Grey_Wolf_Optimizer/
├── Parallel_Cellular_Algorithm/
├── Gene_Expression_Algorithm/
├── record.pdf          → complete lab record
├── requirements.txt
└── README.md
```

Every folder has the same layout: the Python code, plus an `output/` folder with the printed result and the graphs.

---

## 🚀 Getting started

```bash
# Clone the repository
git clone https://github.com/priyanshusharan-cmd/bio-inspired-system.git
cd bio-inspired-system

# Install dependencies
pip install -r requirements.txt

# Run any experiment
python3 Grey_Wolf_Optimizer/grey_wolf.py
```

> 💡 Every program uses a fixed random seed, so it prints the same result each time you run it.

---

<div align="center">

Made by **Priyanshu Sharan** · B.M.S. College of Engineering, Bengaluru

</div>
