import random
from abc import ABC, abstractmethod
from typing import Dict, Tuple

class Environment:
    """Represents the environment where the vacuum cleaner operates"""
    def __init__(self, size: Tuple[int, int] = (2, 1)):
        self.width, self.height = size
        self.grid = self._initialize_grid()
        self.time = 0
        
    def _initialize_grid(self) -> Dict[Tuple[int, int], bool]:
        """Create grid with random dirt (True=dirty, False=clean)"""
        return {(x, y): random.choice([True, False])
                for x in range(self.width)
                for y in range(self.height)}
    
    def is_dirty(self) -> bool:
        """Check if any cell is dirty"""
        return any(self.grid.values())
    
    def get_percept(self, location: Tuple[int, int]) -> dict:
        """Return percept for agent (location and dirt status)"""
        return {
            'location': location,
            'dirty': self.grid[location]
        }
    
    def update(self, action: str, location: Tuple[int, int]) -> None:
        """Update environment based on agent action"""
        self.time += 1
        
        if action == 'SUCK':
            self.grid[location] = False
        elif action == 'ADD_DIRT':
            # Randomly add dirt to some cells
            for loc in self.grid:
                if random.random() < 0.2:  # 20% chance to add dirt
                    self.grid[loc] = True
    
    def render(self) -> None:
        """Visualize the environment"""
        print(f"\nEnvironment (Time: {self.time})")
        for y in range(self.height):
            row = []
            for x in range(self.width):
                status = 'D' if self.grid[(x, y)] else 'C'
                row.append(f"{status}")
            print(" ".join(row))


class VacuumAgent(ABC):
    """Abstract base class for vacuum cleaner agents"""
    def __init__(self):
        self.performance = 0
        self.actions_taken = 0
        self.cleaning_log = {}
        
    @abstractmethod
    def agent_function(self, percept: dict) -> str:
        """Implement the agent's decision-making logic"""
        pass
    
    def update_performance(self, action: str) -> None:
        """Update performance metrics based on action taken"""
        self.actions_taken += 1
        
        # Performance rewards/penalties
        performance_rules = {
            'SUCK': 10,    # Reward for cleaning
            'MOVE_LEFT': -1,
            'MOVE_RIGHT': -1,
            'MOVE_UP': -1,
            'MOVE_DOWN': -1,
            'IDLE': -0.5    # Small penalty for doing nothing
        }
        
        self.performance += performance_rules.get(action, 0)
    
    def record_cleaning(self, location: Tuple[int, int]) -> None:
        """Record cleaning activity at location"""
        self.cleaning_log[location] = self.cleaning_log.get(location, 0) + 1
    
    def get_stats(self) -> dict:
        """Return agent statistics"""
        return {
            'performance': self.performance,
            'actions_taken': self.actions_taken,
            'cleaning_counts': self.cleaning_log
        }


class SimpleReflexAgent(VacuumAgent):
    """Simple reflex agent that reacts only to current percept"""
    def agent_function(self, percept: dict) -> str:
        if percept['dirty']:
            self.record_cleaning(percept['location'])
            return 'SUCK'
        
        # Random move if clean
        return random.choice(['MOVE_LEFT', 'MOVE_RIGHT', 'MOVE_UP', 'MOVE_DOWN'])


class ModelBasedAgent(VacuumAgent):
    """Agent that maintains internal state about the environment"""
    def __init__(self, env_size: Tuple[int, int]):
        super().__init__()
        self.model = {}  # Internal representation of environment
        self.last_action = None
        self.location = (0, 0)  # Starting position
        self.unvisited = set((x, y)
                           for x in range(env_size[0])
                           for y in range(env_size[1]))
        
    def agent_function(self, percept: dict) -> str:
        # Update internal model
        self.location = percept['location']
        self.model[self.location] = percept['dirty']
        
        if self.location in self.unvisited:
            self.unvisited.remove(self.location)
        
        # If current location is dirty, clean it
        if percept['dirty']:
            self.record_cleaning(self.location)
            return 'SUCK'
        
        # If there are unvisited locations, go to the nearest one
        if self.unvisited:
            nearest = min(self.unvisited, 
                         key=lambda loc: abs(loc[0]-self.location[0]) + abs(loc[1]-self.location[1]))
            return self._move_toward(nearest)
        
        # Otherwise, check model for dirty locations
        dirty_locations = [loc for loc, dirty in self.model.items() if dirty]
        if dirty_locations:
            nearest_dirty = min(dirty_locations,
                              key=lambda loc: abs(loc[0]-self.location[0]) + abs(loc[1]-self.location[1]))
            return self._move_toward(nearest_dirty)
        
        # If all clean, move randomly to check for new dirt
        return random.choice(['MOVE_LEFT', 'MOVE_RIGHT', 'MOVE_UP', 'MOVE_DOWN'])
    
    def _move_toward(self, target: Tuple[int, int]) -> str:
        """Determine best move to reach target location"""
        dx = target[0] - self.location[0]
        dy = target[1] - self.location[1]
        
        if abs(dx) > abs(dy):
            return 'MOVE_RIGHT' if dx > 0 else 'MOVE_LEFT'
        else:
            return 'MOVE_DOWN' if dy > 0 else 'MOVE_UP'


class GoalBasedAgent(VacuumAgent):
    """Agent that plans actions to achieve complete cleaning"""
    def __init__(self, env_size: Tuple[int, int]):
        super().__init__()
        self.width, self.height = env_size
        self.location = (0, 0)
        self.cleaning_goal = False
        
    def agent_function(self, percept: dict) -> str:
        self.location = percept['location']
        
        if percept['dirty']:
            self.record_cleaning(self.location)
            return 'SUCK'
        
        if not self.cleaning_goal:
            # Implement simple coverage algorithm (boustrophedon pattern)
            x, y = self.location
            
            if x < self.width - 1:
                return 'MOVE_RIGHT'
            elif y < self.height - 1:
                return 'MOVE_DOWN'
            else:
                self.cleaning_goal = True  # All locations visited
        
        # After complete coverage, check for new dirt
        return 'IDLE'


def simulate(agent_type: str, steps: int = 100, env_size: Tuple[int, int] = (5, 5)):
    """Run simulation with specified agent type"""
    env = Environment(env_size)
    
    # Create appropriate agent
    if agent_type == 'reflex':
        agent = SimpleReflexAgent()
    elif agent_type == 'model':
        agent = ModelBasedAgent(env_size)
    elif agent_type == 'goal':
        agent = GoalBasedAgent(env_size)
    else:
        raise ValueError("Invalid agent type")
    
    # Starting position
    location = (0, 0)
    
    print(f"Starting simulation with {agent_type} agent")
    print(f"Initial environment (D=Dirty, C=Clean):")
    env.render()
    
    for step in range(steps):
        percept = env.get_percept(location)
        action = agent.agent_function(percept)
        
        # Update environment and agent performance
        env.update(action, location)
        agent.update_performance(action)
        
        # Update location based on action
        x, y = location
        if action == 'MOVE_LEFT' and x > 0:
            location = (x-1, y)
        elif action == 'MOVE_RIGHT' and x < env.width-1:
            location = (x+1, y)
        elif action == 'MOVE_UP' and y > 0:
            location = (x, y-1)
        elif action == 'MOVE_DOWN' and y < env.height-1:
            location = (x, y+1)
        
        # Occasionally add dirt to environment
        if random.random() < 0.1:
            env.update('ADD_DIRT', location)
        
        # Print every 10 steps
        if step % 10 == 0:
            env.render()
            stats = agent.get_stats()
            print(f"Performance: {stats['performance']}, Actions: {stats['actions_taken']}")
    
    print("\nSimulation complete!")
    env.render()
    stats = agent.get_stats()
    print("\nFinal Statistics:")
    print(f"Performance score: {stats['performance']}")
    print(f"Total actions taken: {stats['actions_taken']}")
    print(f"Cleaning counts by location:")
    for loc, count in stats['cleaning_counts'].items():
        print(f"  {loc}: {count} times")


if __name__ == "__main__":
    # Run simulations with different agent types
    print("=== Simple Reflex Agent ===")
    simulate('reflex', steps=50, env_size=(3, 3))
    
    print("\n=== Model-Based Agent ===")
    simulate('model', steps=50, env_size=(3, 3))
    
    print("\n=== Goal-Based Agent ===")
    simulate('goal', steps=50, env_size=(3, 3))