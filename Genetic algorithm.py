import random

# Define constants
POPULATION_SIZE = 6   # Number of individuals in the population
NUM_GENERATIONS = 10  # Number of generations
CHROMOSOME_LENGTH = 5 # Length of binary chromosome (5 bits for values from 0 to 31)
MUTATION_RATE = 0.1   # Probability of mutation per gene

# Fitness function: here, we're maximizing f(x) = x^2
def fitness_function(x):
    return x ** 2

# Convert binary chromosome to integer
def decode_chromosome(chromosome):
    return int("".join(str(bit) for bit in chromosome), 2)

# Initialize population with random binary chromosomes
def initialize_population():
    return [[random.randint(0, 1) for _ in range(CHROMOSOME_LENGTH)] for _ in range(POPULATION_SIZE)]

# Selection using roulette wheel based on fitness
def select_parents(population):
    fitness_values = [fitness_function(decode_chromosome(ind)) for ind in population]
    total_fitness = sum(fitness_values)
    selection_probs = [f / total_fitness for f in fitness_values]
    parents = random.choices(population, weights=selection_probs, k=2)
    return parents

# Crossover function: one-point crossover
def crossover(parent1, parent2):
    crossover_point = random.randint(1, CHROMOSOME_LENGTH - 1)
    child1 = parent1[:crossover_point] + parent2[crossover_point:]
    child2 = parent2[:crossover_point] + parent1[crossover_point:]
    return child1, child2

# Mutation function: flips a random bit in the chromosome
def mutate(chromosome):
    for i in range(CHROMOSOME_LENGTH):
        if random.random() < MUTATION_RATE:
            chromosome[i] = 1 - chromosome[i]  # Flip the bit
    return chromosome

# Main GA loop
population = initialize_population()
for generation in range(NUM_GENERATIONS):
    # Evaluate fitness of population
    decoded_values = [decode_chromosome(ind) for ind in population]
    fitness_values = [fitness_function(x) for x in decoded_values]

    # Print best solution of current generation
    best_individual = population[fitness_values.index(max(fitness_values))]
    best_value = decode_chromosome(best_individual)
    print(f"Generation {generation}: Best solution = {best_value}, Fitness = {fitness_function(best_value)}")

    # Selection, Crossover, and Mutation to create next generation
    next_population = []
    while len(next_population) < POPULATION_SIZE:
        parent1, parent2 = select_parents(population)
        child1, child2 = crossover(parent1, parent2)
        next_population.append(mutate(child1))
        if len(next_population) < POPULATION_SIZE:
            next_population.append(mutate(child2))

    # Update population for the next generation
    population = next_population
