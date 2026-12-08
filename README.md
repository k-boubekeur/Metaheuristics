# Metaheuristics for the Traveling Salesman Problem (TSP)

**A comparative study of six optimization algorithms applied to the Traveling Salesman Problem using 20 cities in Algeria.**

---

## Overview

This project explores the application of search and metaheuristic algorithms to the **Traveling Salesman Problem (TSP)**, a well-known combinatorial optimization problem.

The objective is to find a short route that visits each of the 20 selected Algerian cities exactly once, starting and ending in **Algiers**.

Six different optimization approaches are implemented and compared based on their solution quality and execution time.

## Algorithms

The project implements the following algorithms:

| Algorithm | Description |
|---|---|
| Random Search | Explores randomly generated solutions. |
| Local Search | Iteratively accepts the first improving neighbor. |
| Hill Climbing | Selects the best neighboring solution. |
| Simulated Annealing | Uses a cooling schedule to explore the solution space and escape local optima. |
| Tabu Search | Uses a tabu list to prevent revisiting recent solutions. |
| Genetic Algorithm | Evolves a population through selection, crossover, and mutation. |

## Methodology

- **Solution representation:** A route represented as an ordered sequence of cities.
- **Initial solution:** A randomly generated route starting and ending in Algiers.
- **Objective function:** Minimize the total Euclidean distance of the route.
- **Neighborhood generation:** Swap operations between two cities.
- **Evaluation criteria:** Total route distance (km) and execution time (seconds).

## Technologies

- Python 3
- CSV – Dataset management
- Math – Distance calculations
- Random – Randomized search and optimization
- Time – Execution time measurement

## Project Structure

```text
Metaheuristics/
│
├── Projet3final.py
├── algeria_20_cities_xy.csv
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/k-boubekeur/Metaheuristics.git
```

### 2. Navigate to the project directory

```bash
cd Metaheuristics
```

### 3. Run the program

```bash
python Projet3final.py
```

No additional Python packages are required. The project uses standard Python libraries.

## Performance Evaluation

Each algorithm is executed and evaluated according to:

- Best route distance.
- Execution time.
- Quality of the obtained solution.

The program displays the results in the terminal and ranks the algorithms according to the shortest route found.

## Reproducibility

A fixed random seed (`42`) is used to make the randomized experiments reproducible under the same execution environment.

## Author

**Khadidja Boubekeur**

- GitHub: [@k-boubekeur](https://github.com/k-boubekeur)

---

*Academic project – Metaheuristics and Combinatorial Optimization.*
