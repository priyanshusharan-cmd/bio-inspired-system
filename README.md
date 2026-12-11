# Bio Inspired Systems Lab (23CS5BSBIS)

**Name:** Priyanshu Sharan
**USN:** 1WA24CS223
**Section:** 5th Semester, O Section, CSE, B.M.S. College of Engineering

Python implementations of the seven Bio Inspired Systems lab experiments.

| No. | Experiment | Problem solved | Folder |
|---|---|---|---|
| 1 | Genetic Algorithm for Optimization Problems | Minimise Rastrigin's function | [01_Genetic_Algorithm](01_Genetic_Algorithm) |
| 2 | Particle Swarm Optimization for Function Optimization | Minimise Rastrigin's function | [02_Particle_Swarm_Optimization](02_Particle_Swarm_Optimization) |
| 3 | Ant Colony Optimization for the Traveling Salesman Problem | Shortest tour of 10 cities | [03_Ant_Colony_Optimization_TSP](03_Ant_Colony_Optimization_TSP) |
| 4 | Cuckoo Search (CS) | Minimise the Sphere function (5 variables) | [04_Cuckoo_Search](04_Cuckoo_Search) |
| 5 | Grey Wolf Optimizer (GWO) | Economic dispatch of 3 generators (850 MW) | [05_Grey_Wolf_Optimizer](05_Grey_Wolf_Optimizer) |
| 6 | Parallel Cellular Algorithms and Programs | Minimise x² + y² on a 10 × 10 cell grid | [06_Parallel_Cellular_Algorithm](06_Parallel_Cellular_Algorithm) |
| 7 | Optimization via Gene Expression Algorithms | Minimise x² + y² using binary genes | [07_Gene_Expression_Algorithm](07_Gene_Expression_Algorithm) |

Each folder has the Python code and an `output` folder with the printed output (`output.txt`) and the graphs.

## How to run

```bash
pip install -r requirements.txt
python3 01_Genetic_Algorithm/p1_genetic_algorithm.py
```

Each experiment uses a fixed random seed, so it prints the same result every time.
