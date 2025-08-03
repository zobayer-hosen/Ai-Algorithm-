import random

class VacuumCleanerAgent:
    def __init__(self):
        self.location = random.choice(['A', 'B'])  # Start at random location
        self.performance = 0
        self.cleaned = {'A': 0, 'B': 0}  # Track cleaning count per location
    
    def perceive_and_act(self, environment):
        """Perceive the environment and take appropriate action"""
        current_location_dirty = environment[self.location]
        
        if current_location_dirty:
            # Clean the current location
            environment[self.location] = False
            self.performance += 10  # Reward for cleaning
            self.cleaned[self.location] += 1
            print(f"Cleaned {self.location}")
        else:
            # Move to other location
            other_location = 'B' if self.location == 'A' else 'A'
            self.location = other_location
            self.performance -= 1  # Cost for moving
            print(f"Moved to {other_location}")
    
    def get_performance(self):
        """Return the agent's performance score"""
        return self.performance
    
    def get_cleaning_stats(self):
        """Return cleaning statistics"""
        return self.cleaned


class Environment:
    def __init__(self):
        # Initialize environment with random dirt (True=dirty, False=clean)
        self.locations = {
            'A': random.choice([True, False]),
            'B': random.choice([True, False])
        }
    
    def is_dirty(self):
        """Check if any location is dirty"""
        return any(self.locations.values())
    
    def get_state(self):
        """Return current environment state"""
        return self.locations.copy()
    
    def add_dirt_randomly(self, probability=0.3):
        """Randomly add dirt to locations with given probability"""
        for location in self.locations:
            if not self.locations[location] and random.random() < probability:
                self.locations[location] = True
                print(f"Dirt added at {location}")


def simulate(num_steps=20):
    """Simulate the vacuum cleaner agent in the environment"""
    env = Environment()
    agent = VacuumCleanerAgent()
    
    print("Initial Environment State:")
    print(f"A: {'Dirty' if env.locations['A'] else 'Clean'}")
    print(f"B: {'Dirty' if env.locations['B'] else 'Clean'}")
    print(f"Agent starts at: {agent.location}\n")
    
    for step in range(1, num_steps + 1):
        print(f"\nStep {step}:")
        agent.perceive_and_act(env.locations)
        
        # Randomly add dirt to simulate a dynamic environment
        if step % 3 == 0:
            env.add_dirt_randomly()
        
        print(f"Current state - A: {'Dirty' if env.locations['A'] else 'Clean'}, "
              f"B: {'Dirty' if env.locations['B'] else 'Clean'}")
        print(f"Agent at: {agent.location}, Performance: {agent.get_performance()}")
    
    print("\nSimulation complete!")
    print(f"Final Performance Score: {agent.get_performance()}")
    stats = agent.get_cleaning_stats()
    print(f"Cleaning stats - A: {stats['A']} times, B: {stats['B']} times")


if __name__ == "__main__":
    simulate()