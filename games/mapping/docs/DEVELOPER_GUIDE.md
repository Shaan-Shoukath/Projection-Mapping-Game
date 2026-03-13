# Indoor Mapping Developer Guide

## 📋 Overview
Technical documentation for the indoor navigation and pathfinding module with A* algorithm implementation.

## 🏗️ Architecture

### Core Components

#### PathFinder Class
- **Purpose**: A* pathfinding algorithm implementation
- **Key Methods**:
  - `find_path()`: Calculate optimal route between points
  - `heuristic()`: Manhattan distance estimation
  - `get_neighbors()`: Adjacent cell discovery
  - `is_valid_position()`: Boundary and obstacle checking

#### IndoorMappingApp Class  
- **Purpose**: Pygame-based UI and user interaction
- **Features**:
  - Interactive destination selection
  - Real-time path visualization
  - Grid-based hall layout
  - Icon loading and rendering

#### Destination System
- **DestinationType Enum**: Categorized destination types
- **Destination DataClass**: Structured location data
- **Icon Management**: PNG loading with fallback graphics

### Grid System Architecture
```python
class PathFinder:
    def __init__(self, width: int, height: int, scale: int = 10):
        self.grid_width = width      # 70 cells
        self.grid_height = height    # 60 cells  
        self.scale = scale          # 10 pixels per cell
        self.grid = self._create_hall_layout()
```

### Hall Layout Generation
```python
def _create_hall_layout(self) -> np.ndarray:
    """Generate walkable hall layout"""
    # Create base grid (1 = walkable, 0 = wall)
    grid = np.ones((self.grid_height, self.grid_width), dtype=int)
    
    # Add walls and obstacles
    # Outer walls
    grid[0, :] = 0  # Top wall
    grid[-1, :] = 0  # Bottom wall
    grid[:, 0] = 0  # Left wall
    grid[:, -1] = 0  # Right wall
    
    # Interior walls for realistic hall layout
    # Implementation creates corridors and rooms
```

## 🔍 Pathfinding Algorithm

### A* Implementation
```python
def find_path(self, start: Tuple[int, int], end: Tuple[int, int]) -> List[Tuple[int, int]]:
    """A* pathfinding with Manhattan heuristic"""
    open_set = []
    heapq.heappush(open_set, (0, start))
    
    came_from = {}
    g_score = {start: 0}
    f_score = {start: self.heuristic(start, end)}
    
    while open_set:
        current = heapq.heappop(open_set)[1]
        
        if current == end:
            return self._reconstruct_path(came_from, current)
        
        for neighbor in self.get_neighbors(current):
            tentative_g = g_score[current] + 1
            
            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score[neighbor] = tentative_g + self.heuristic(neighbor, end)
                heapq.heappush(open_set, (f_score[neighbor], neighbor))
```

### Heuristic Function
```python
def heuristic(self, a: Tuple[int, int], b: Tuple[int, int]) -> int:
    """Manhattan distance heuristic"""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])
```

### Neighbor Discovery
```python
def get_neighbors(self, pos: Tuple[int, int]) -> List[Tuple[int, int]]:
    """Get valid adjacent cells (4-directional movement)"""
    x, y = pos
    neighbors = []
    
    for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        new_x, new_y = x + dx, y + dy
        if self.is_valid_position((new_x, new_y)):
            neighbors.append((new_x, new_y))
    
    return neighbors
```

## 🎨 Rendering System

### Pygame Integration
```python
def __init__(self):
    pygame.init()
    self.screen = pygame.display.set_mode((700, 600))
    pygame.display.set_caption("Indoor Navigation")
    
    # Color scheme
    self.WHITE = (255, 255, 255)
    self.BLACK = (0, 0, 0)
    self.GRAY = (128, 128, 128)
    self.RED = (255, 0, 0)
    self.GREEN = (0, 255, 0)
    self.BLUE = (0, 0, 255)
```

### Grid Visualization
```python
def draw_grid(self):
    """Render hall layout grid"""
    for y in range(self.pathfinder.grid_height):
        for x in range(self.pathfinder.grid_width):
            rect = pygame.Rect(
                x * self.pathfinder.scale,
                y * self.pathfinder.scale,
                self.pathfinder.scale,
                self.pathfinder.scale
            )
            
            if self.pathfinder.grid[y][x] == 1:  # Walkable
                pygame.draw.rect(self.screen, self.WHITE, rect)
            else:  # Wall
                pygame.draw.rect(self.screen, self.BLACK, rect)
```

### Path Visualization
```python
def draw_path(self, path: List[Tuple[int, int]]):
    """Draw directional arrows along path"""
    for i in range(len(path) - 1):
        current = path[i]
        next_pos = path[i + 1]
        
        # Calculate arrow direction
        dx = next_pos[0] - current[0]
        dy = next_pos[1] - current[1]
        
        # Draw arrow at current position
        self.draw_arrow(current, (dx, dy))
```

### Icon Management System
```python
def load_icons(self):
    """Load destination icons with fallback"""
    icons = {}
    icon_dir = Path(__file__).parent / "icons"
    
    for dest_type in DestinationType:
        icon_path = icon_dir / f"{dest_type.value}.png"
        
        if icon_path.exists():
            # Load PNG icon
            icon = pygame.image.load(str(icon_path))
            icons[dest_type] = pygame.transform.scale(icon, (32, 32))
        else:
            # Create fallback colored rectangle
            surface = pygame.Surface((32, 32))
            surface.fill(self.get_type_color(dest_type))
            icons[dest_type] = surface
    
    return icons
```

## ⚙️ Configuration Options

### Grid Customization
```python
# Adjust hall size
pathfinder = PathFinder(
    width=100,      # Larger hall
    height=80,      # Taller hall  
    scale=8         # Smaller cells
)

# Custom layout
def create_custom_layout(self):
    """Override for custom hall designs"""
    grid = np.ones((self.grid_height, self.grid_width))
    # Add custom walls, rooms, corridors
    return grid
```

### Destination Configuration
```python
# Add new destination types
class DestinationType(Enum):
    ENTRANCE = "entrance"
    FOOD = "food"
    BOOKS = "books"
    EXIT = "exit"
    BATHROOM = "bathroom"
    OFFICE = "office"
    MEETING_ROOM = "meeting"  # New type
    ELEVATOR = "elevator"     # New type

# Configure destination positions
destinations = {
    "Main Entrance": Destination("Main Entrance", (5, 30), DestinationType.ENTRANCE),
    "Cafeteria": Destination("Cafeteria", (60, 15), DestinationType.FOOD),
    # Add more destinations...
}
```

### Performance Tuning
```python
# Optimize pathfinding
pathfinder_config = {
    'max_iterations': 1000,     # Prevent infinite loops
    'diagonal_movement': False, # 4-directional only
    'tie_breaking': True,       # Prefer straight paths
    'cache_paths': True         # Store recent calculations
}

# Rendering optimization
render_config = {
    'target_fps': 60,
    'vsync': True,
    'double_buffer': True,
    'hardware_acceleration': True
}
```

## 🔧 Advanced Customization

### Custom Pathfinding Algorithms
```python
class DijkstraPathFinder(PathFinder):
    """Alternative pathfinding implementation"""
    def find_path(self, start, end):
        # Dijkstra's algorithm implementation
        pass

class BidirectionalPathFinder(PathFinder):
    """Bidirectional A* for large maps"""
    def find_path(self, start, end):
        # Search from both start and end
        pass
```

### Dynamic Obstacles
```python
def add_temporary_obstacle(self, pos: Tuple[int, int], duration: int):
    """Add temporary blocking obstacle"""
    self.grid[pos[1]][pos[0]] = 0
    # Schedule removal after duration
    
def update_dynamic_obstacles(self):
    """Update temporary obstacles"""
    # Remove expired obstacles
    # Add new dynamic blocks
```

### Multi-floor Support
```python
class MultiFloorPathFinder:
    def __init__(self, floors: List[np.ndarray]):
        self.floors = floors
        self.elevators = {}  # Floor connections
    
    def find_path_3d(self, start: Tuple[int, int, int], end: Tuple[int, int, int]):
        """3D pathfinding across floors"""
        # Implementation for multi-level navigation
        pass
```

## 🧪 Testing and Validation

### Unit Testing
```python
import unittest

class TestPathFinder(unittest.TestCase):
    def setUp(self):
        self.pathfinder = PathFinder(10, 10, 10)
    
    def test_pathfinding(self):
        path = self.pathfinder.find_path((1, 1), (8, 8))
        self.assertIsNotNone(path)
        self.assertEqual(path[0], (1, 1))
        self.assertEqual(path[-1], (8, 8))
    
    def test_obstacle_avoidance(self):
        # Add obstacle
        self.pathfinder.grid[5][5] = 0
        path = self.pathfinder.find_path((0, 5), (9, 5))
        # Verify path goes around obstacle
        self.assertNotIn((5, 5), path)
```

### Performance Benchmarks
```python
def benchmark_pathfinding():
    """Measure pathfinding performance"""
    pathfinder = PathFinder(100, 100)
    
    start_time = time.time()
    for _ in range(1000):
        path = pathfinder.find_path((0, 0), (99, 99))
    end_time = time.time()
    
    avg_time = (end_time - start_time) / 1000
    print(f"Average pathfinding time: {avg_time:.4f}s")
```

## 📚 API Reference

### PathFinder Methods
```python
def find_path(start, end) -> List[Tuple[int, int]]  # Calculate route
def heuristic(a, b) -> int                          # Distance estimate
def get_neighbors(pos) -> List[Tuple[int, int]]     # Adjacent cells
def is_valid_position(pos) -> bool                  # Position validation
def get_grid_value(pos) -> int                      # Cell accessibility
```

### IndoorMappingApp Methods  
```python
def run()                           # Main application loop
def handle_click(pos)              # Process mouse clicks
def draw_grid()                    # Render hall layout
def draw_destinations()            # Render destination icons
def draw_path(path)               # Visualize calculated route
def clear_path()                  # Remove current path display
```

## 🔗 Dependencies and Integration

### Required Libraries
```python
import pygame      # UI framework and rendering
import numpy as np # Grid operations and arrays
import heapq      # Priority queue for A* algorithm
import json       # Configuration file handling
import os         # File system operations
from pathlib import Path  # Modern file path handling
```

### Module Interface
```python
class MappingModule:
    def __init__(self):
        self.name = "Indoor Navigation Mapping"
        self.description = "Navigate indoor spaces with pathfinding"
    
    def run(self):
        app = IndoorMappingApp()
        app.run()

# Required for launcher discovery
module = MappingModule()
```

---

*This developer guide provides complete technical documentation for extending and customizing the indoor mapping navigation system.*