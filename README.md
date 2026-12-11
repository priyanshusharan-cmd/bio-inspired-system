# Bio Inspired Systems Lab (23CS5BSBIS)

**Name:** Priyanshu Sharan
**USN:** 1WA24CS223
**Section:** 5th Semester, O Section, CSE, B.M.S. College of Engineering

Python implementations of the seven Bio Inspired Systems lab experiments.

| Experiment | Problem solved | Folder |
|---|---|---|
| Genetic Algorithm for Optimization Problems | Minimise Rastrigin's function | [Genetic_Algorithm](Genetic_Algorithm) |
| Particle Swarm Optimization for Function Optimization | Minimise Rastrigin's function | [Particle_Swarm_Optimization](Particle_Swarm_Optimization) |
| Ant Colony Optimization for the Traveling Salesman Problem | Shortest tour of 10 cities | [Ant_Colony_Optimization_TSP](Ant_Colony_Optimization_TSP) |
| Cuckoo Search (CS) | Minimise the Sphere function (5 variables) | [Cuckoo_Search](Cuckoo_Search) |
| Grey Wolf Optimizer (GWO) | Economic dispatch of 3 generators (850 MW) | [Grey_Wolf_Optimizer](Grey_Wolf_Optimizer) |
| Parallel Cellular Algorithms and Programs | Minimise x² + y² on a 10 × 10 cell grid | [Parallel_Cellular_Algorithm](Parallel_Cellular_Algorithm) |
| Optimization via Gene Expression Algorithms | Minimise x² + y² using binary genes | [Gene_Expression_Algorithm](Gene_Expression_Algorithm) |

Each folder has the Python code and an `output` folder with the printed output (`output.txt`) and the graphs.

## How to run

```bash
pip install -r requirements.txt
python3 Genetic_Algorithm/genetic_algorithm.py
```

Each experiment uses a fixed random seed, so it prints the same result every time.
