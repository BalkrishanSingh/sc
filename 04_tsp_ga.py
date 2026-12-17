# Practical 4: Travelling Salesman Problem using Genetic Algorithm

import random

random.seed(21)

CITIES = ["A", "B", "C", "D", "E", "F"]

# DIST[i][j] = distance between city i and city j
DIST = [
    [0, 12, 10, 19, 8, 15],
    [12, 0, 3, 7, 2, 11],
    [10, 3, 0, 6, 20, 4],
    [19, 7, 6, 0, 4, 9],
    [8, 2, 20, 4, 0, 13],
    [15, 11, 4, 9, 13, 0],
]

POP_SIZE = 10
GENERATIONS = 50
MUTATION_RATE = 0.2


def route_distance(route):
    # Total distance including the return to the starting city
    total = 0
    for i in range(len(route)):
        total += DIST[route[i]][route[(i + 1) % len(route)]]
    return total


def fitness(route):
    # Shorter route means higher fitness
    return 1 / route_distance(route)


def random_route():
    route = list(range(len(CITIES)))
    random.shuffle(route)
    return route


def select(population):
    # Tournament selection: pick 3 routes at random and keep the best one
    return max(random.sample(population, 3), key=fitness)


def crossover(parent1, parent2):
    # Ordered crossover: copy a slice from parent1,
    # then fill the remaining cities in the order they appear in parent2
    a, b = sorted(random.sample(range(len(parent1)), 2))
    part = parent1[a:b]
    return part + [city for city in parent2 if city not in part]


def mutate(route):
    # Swap mutation: exchange the positions of two cities
    if random.random() < MUTATION_RATE:
        i, j = random.sample(range(len(route)), 2)
        route[i], route[j] = route[j], route[i]
    return route


def route_name(route):
    names = [CITIES[i] for i in route]
    return " -> ".join(names + [names[0]])


print("Name: Balkrishan Singh")
print("URN: 2302492\n")

population = [random_route() for _ in range(POP_SIZE)]

for gen in range(1, GENERATIONS + 1):
    best = min(population, key=route_distance)
    if gen == 1 or gen % 10 == 0:
        distance = route_distance(best)
        print(f"Generation {gen:<3} {route_name(best)}   Distance = {distance}")

    # Elitism: the best route always survives to the next generation
    new_population = [best]
    while len(new_population) < POP_SIZE:
        child = crossover(select(population), select(population))
        new_population.append(mutate(child))
    population = new_population

best = min(population, key=route_distance)
print("\nShortest route found:", route_name(best))
print("Total distance:", route_distance(best))
