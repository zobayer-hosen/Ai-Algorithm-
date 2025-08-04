import random

def fitness(x):
    return sum(x)

def mutate(x):
    idx = random.randint(0, len(x)-1)
    x[idx] = 1 - x[idx]
    return x

def crossover(p1, p2):
    point = random.randint(1, len(p1)-2)
    return p1[:point] + p2[point:]

def genetic_algorithm():
    population = [[random.randint(0,1) for _ in range(5)] for _ in range(6)]
    for generation in range(10):
        population = sorted(population, key=fitness, reverse=True)
        print("Gen", generation, "Best:", population[0], "Fitness:", fitness(population[0]))
        next_gen = population[:2]
        while len(next_gen) < len(population):
            p1, p2 = random.choices(population[:4], k=2)
            child = crossover(p1.copy(), p2.copy())
            if random.random() < 0.2:
                child = mutate(child)
            next_gen.append(child)
        population = next_gen

genetic_algorithm()