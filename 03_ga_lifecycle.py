# Practical 3: Life cycle of a Genetic Algorithm
# Problem: find x in [0, 31] that gives the largest value of f(x) = x^2

import random

random.seed(77)

BITS = 5             # each chromosome is a 5-bit binary string
POP_SIZE = 4
GENERATIONS = 5
MUTATION_RATE = 0.1


def fitness(chrom):
    x = int(chrom, 2)
    return x * x


def random_chromosome():
    return "".join(random.choice("01") for _ in range(BITS))


def select(population):
    # Roulette wheel: fitter chromosomes get a bigger slice of the wheel
    # (+1 so that a chromosome with fitness 0 still has a tiny chance)
    weights = [fitness(c) + 1 for c in population]
    return random.choices(population, weights=weights)[0]


def crossover(parent1, parent2):
    # Single point crossover
    point = random.randint(1, BITS - 1)
    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]
    return child1, child2


def mutate(chrom):
    # Flip each bit with a small probability
    bits = list(chrom)
    for i in range(BITS):
        if random.random() < MUTATION_RATE:
            bits[i] = "1" if bits[i] == "0" else "0"
    return "".join(bits)


print("Name: Balkrishan Singh")
print("URN: 2302492\n")

# Step 1: Initialization
population = [random_chromosome() for _ in range(POP_SIZE)]

for gen in range(1, GENERATIONS + 1):
    # Step 2: Fitness evaluation
    print(f"Generation {gen}")
    print("  Chromosome   x    f(x)")
    for chrom in population:
        print(f"  {chrom}        {int(chrom, 2):<4} {fitness(chrom)}")
    best = max(population, key=fitness)
    average = sum(fitness(c) for c in population) / POP_SIZE
    print(f"  Average fitness: {average}")
    print(f"  Best: {best} (x = {int(best, 2)}, f(x) = {fitness(best)})\n")

    # Steps 3 to 5: Selection, Crossover and Mutation
    new_population = []
    while len(new_population) < POP_SIZE:
        parent1 = select(population)
        parent2 = select(population)
        child1, child2 = crossover(parent1, parent2)
        new_population += [mutate(child1), mutate(child2)]

    # Step 6: Replacement
    population = new_population
