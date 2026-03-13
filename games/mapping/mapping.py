"""
Live Camera Mapping Module for Projection Mapping Suite
Features live camera feed with interactive pathfinding and icon placement
"""

import pygame
import cv2  
import numpy as np
import os
import sys
from typing import Dict, List, Tuple, Optional, Set
from dataclasses import dataclass
from pathlib import Path

# Add project root to path for imports
current_dir = os.path.dirname(__file__)
project_root = os.path.dirname(os.path.dirname(current_dir))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

try:
    from color_detection.recognizer import ColorRecognizer
except ImportError as e:
    print(f"Camera system not available: {e}")
    ColorRecognizer = None


@dataclass
class MapIcon:
    """An icon placed on the map"""
    name: str
    position: Tuple[int, int]
    icon_surface: pygame.Surface
    filename: str


@dataclass 
class PathNode:
    """A node in the pathfinding grid"""
    x: int
    y: int
    g_cost: float = float('inf')
    h_cost: float = 0
    f_cost: float = float('inf')
    parent: Optional['PathNode'] = None


class CameraMappingSystem:
    """Live camera mapping system with pathfinding"""
    
    def __init__(self, width: int = 800, height: int = 600):
        self.width = width
        self.height = height
        self.screen = None
        self.camera = None
        self.font = None
        
        # Grid settings for pathfinding
        self.grid_size = 20  # Size of each grid cell
        self.grid_width = width // self.grid_size
        self.grid_height = height // self.grid_size
        
        # Create pathfinding grid (0 = walkable, 1 = blocked)
        self.grid = np.zeros((self.grid_height, self.grid_width), dtype=int)
        
        # Map data
        self.icons: Dict[str, MapIcon] = {}
        self.available_icons: Dict[str, pygame.Surface] = {}
        self.icon_display_names: Dict[str, str] = {}  # Custom display names
        self.blocked_areas: Set[Tuple[int, int]] = set()
        
        # Navigation
        self.entrance_pos = (1, 1)  # Fixed entrance point
        self.current_position = (1, 1)  # Your current standing position
        self.current_path: List[Tuple[int, int]] = []
        self.selected_destination: Optional[str] = None
        
        # UI state
        self.mode = "navigate"  # "navigate", "place_icon", "block_area", "set_position", "create_custom"
        self.selected_icon_type = None
        self.mouse_pos = (0, 0)
        self.custom_creation_active = False
        self.custom_name_input = ""
        self.custom_emoji_input = ""
        self.custom_input_phase = "name"  # "name" -> "emoji" -> "done"
        self.help_window_open = False
        self.projection_mode = False  # Clean projection view without UI
        self.floor_projection_window = None  # Separate window for floor projection
        
        # Colors
        self.colors = {
            'background': (20, 20, 30),
            'grid': (50, 50, 60),
            'blocked': (200, 50, 50),
            'path': (50, 200, 50),
            'entrance': (0, 255, 0),
            'current_position': (255, 200, 0),  # Orange for current position
            'ui_bg': (40, 40, 50),
            'text': (255, 255, 255),
            'button': (70, 70, 80),
            'button_hover': (90, 90, 100)
        }
        
        print("Camera Mapping System initialized")
        
    def initialize(self) -> bool:
        """Initialize the mapping system"""
        pygame.init()
        
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Live Camera Mapping - Projection Suite")
        
        # Initialize fonts
        self.font = pygame.font.Font(None, 24)
        self.font_small = pygame.font.Font(None, 18)
        
        # Initialize camera if available
        if ColorRecognizer:
            self.camera = ColorRecognizer()
            if not self.camera.initialize():
                print("Camera initialization failed, using static background")
                self.camera = None
        
        # Load available icons
        self._load_available_icons()
        
        # Set entrance as walkable
        self.grid[self.entrance_pos[1]][self.entrance_pos[0]] = 0
        
        print("Mapping system ready")
        return True
    
    def _load_available_icons(self):
        """Load all available icons from local icons folder"""
        icons_dir = Path(current_dir) / "icons"
        
        if not icons_dir.exists():
            print("Icons directory not found, creating default icons...")
            print(f"To add custom icons, create: {icons_dir}")
            self._create_default_icons()
            return
        
        self.available_icons = {}
        
        for icon_file in icons_dir.glob("*.png"):
            try:
                icon_surface = pygame.image.load(str(icon_file))
                icon_surface = pygame.transform.scale(icon_surface, (20, 20))  # Smaller for easy placement
                icon_name = icon_file.stem  # filename without extension
                self.available_icons[icon_name] = icon_surface
                
                # Create display name (capitalize and add spaces)
                display_name = icon_name.replace("_", " ").title()
                self.icon_display_names[icon_name] = display_name
                
                print(f"Loaded icon: {icon_name} -> {display_name}")
            except Exception as e:
                print(f"Failed to load icon {icon_file}: {e}")
        
        if not self.available_icons:
            self._create_default_icons()
        else:
            print(f"Loaded {len(self.available_icons)} custom icons")
    
    def _create_default_icons(self):
        """Create simple colored circle icons for easy placement"""
        # Define simple colored circles with intuitive keyboard shortcuts
        icon_config = {
            "food": {"name": "Food Court", "color": (255, 80, 80)},      # F key - Red
            "books": {"name": "Library", "color": (80, 80, 255)},        # B key - Blue  
            "restroom": {"name": "Restroom", "color": (80, 255, 80)},    # R key - Green
            "info": {"name": "Information", "color": (255, 255, 80)},    # I key - Yellow
            "exit": {"name": "Exit", "color": (255, 80, 255)},           # E key - Purple
            "office": {"name": "Office", "color": (255, 165, 0)},        # O key - Orange
            "parking": {"name": "Parking", "color": (128, 128, 128)},    # P key - Gray
            "medical": {"name": "Medical", "color": (255, 192, 203)}     # M key - Pink
        }
        
        for icon_type, config in icon_config.items():
            # Create professional icon (40x40)
            surface = pygame.Surface((40, 40), pygame.SRCALPHA)
            
            # Draw outer circle with gradient effect
            pygame.draw.circle(surface, config["color"], (20, 20), 18)
            pygame.draw.circle(surface, (255, 255, 255), (20, 20), 18, 3)
            
            # Draw inner circle for better contrast
            inner_color = tuple(max(0, c - 40) for c in config["color"])
            pygame.draw.circle(surface, inner_color, (20, 20), 14)
            
            # Add highlight for 3D effect
            pygame.draw.circle(surface, (255, 255, 255, 180), (16, 16), 6)
            
            # Add text symbol in center
            symbol = icon_type[0].upper()  # First letter of type
            text_surf = pygame.font.Font(None, 24).render(symbol, True, (255, 255, 255))
            text_rect = text_surf.get_rect(center=(20, 20))
            surface.blit(text_surf, text_rect)
            
            self.available_icons[icon_type] = surface
            # Store the display name
            self.icon_display_names[icon_type] = config["name"]
        
        print(f"Created {len(icon_config)} simple circle icons")
    
    def _create_custom_location(self):
        """Create a custom location with user-provided name and emoji"""
        if not self.custom_name_input.strip():
            print("Please enter a name for the location")
            return
        
        if not self.custom_emoji_input.strip():
            print("Please enter an emoji for the location icon")
            return
        
        # Generate a unique key from the name
        location_key = self.custom_name_input.lower().replace(" ", "_").replace("-", "_")
        
        # Use the required emoji
        display_symbol = self.custom_emoji_input
        
        # Create a random bright color for the custom location
        import random
        colors = [
            (255, 120, 120), (120, 255, 120), (120, 120, 255),
            (255, 255, 120), (255, 120, 255), (120, 255, 255),
            (255, 180, 120), (180, 255, 120), (120, 180, 255)
        ]
        color = random.choice(colors)
        
        # Create a larger, more professional icon (40x40)
        surface = pygame.Surface((40, 40), pygame.SRCALPHA)
        
        # Draw outer circle with gradient effect
        pygame.draw.circle(surface, color, (20, 20), 18)
        pygame.draw.circle(surface, (255, 255, 255), (20, 20), 18, 3)
        
        # Draw inner circle for better contrast
        inner_color = tuple(max(0, c - 40) for c in color)
        pygame.draw.circle(surface, inner_color, (20, 20), 14)
        
        # Add highlight for 3D effect
        pygame.draw.circle(surface, (255, 255, 255, 180), (16, 16), 6)
        
        # Render emoji in the center with white circle background
        try:
            # Create white circle background for emoji
            pygame.draw.circle(surface, (255, 255, 255), (20, 20), 15)
            pygame.draw.circle(surface, (200, 200, 200), (20, 20), 15, 1)
            
            # Render emoji with larger font for better visibility
            text_surf = pygame.font.Font(None, 28).render(display_symbol, True, (0, 0, 0))
            text_rect = text_surf.get_rect(center=(20, 20))
            surface.blit(text_surf, text_rect)
        except:
            # Fallback to simple text
            text_surf = pygame.font.Font(None, 20).render(display_symbol, True, (255, 255, 255))
            text_rect = text_surf.get_rect(center=(20, 20))
            surface.blit(text_surf, text_rect)
        
        # Store the icon and name
        self.available_icons[location_key] = surface
        self.icon_display_names[location_key] = self.custom_name_input.strip()
        
        # Set this as the selected icon type for placement
        self.selected_icon_type = location_key
        self.mode = "place_icon"
        
        print(f"Created custom location: '{self.custom_name_input}' ({display_symbol})")
        print("Click on the map to place this location")
        
        # Clear input fields and reset phase
        self.custom_name_input = ""
        self.custom_emoji_input = ""
        self.custom_input_phase = "name"
        self.custom_creation_active = False
    
    def _get_camera_frame(self):
        """Get current camera frame"""
        if self.camera:
            return self.camera.get_current_frame()
        return None
    
    def _screen_to_grid(self, screen_pos: Tuple[int, int]) -> Tuple[int, int]:
        """Convert screen coordinates to grid coordinates"""
        x, y = screen_pos
        grid_x = x // self.grid_size
        grid_y = y // self.grid_size
        return (grid_x, grid_y)
    
    def _grid_to_screen(self, grid_pos: Tuple[int, int]) -> Tuple[int, int]:
        """Convert grid coordinates to screen coordinates"""
        grid_x, grid_y = grid_pos
        screen_x = grid_x * self.grid_size + self.grid_size // 2
        screen_y = grid_y * self.grid_size + self.grid_size // 2
        return (screen_x, screen_y)
    
    def _is_valid_grid_pos(self, pos: Tuple[int, int]) -> bool:
        """Check if grid position is valid"""
        x, y = pos
        return 0 <= x < self.grid_width and 0 <= y < self.grid_height
    
    def place_icon(self, screen_pos: Tuple[int, int], icon_type: str):
        """Place an icon at the specified position"""
        if icon_type not in self.available_icons:
            print(f"Icon type '{icon_type}' not available")
            return False
        
        # Remove existing icon with same name
        self.icons = {k: v for k, v in self.icons.items() if v.name != icon_type}
        
        # Create new icon
        icon = MapIcon(
            name=icon_type,
            position=screen_pos,
            icon_surface=self.available_icons[icon_type],
            filename=f"{icon_type}.png"
        )
        
        # Use position as unique key
        key = f"{icon_type}_{screen_pos[0]}_{screen_pos[1]}"
        self.icons[key] = icon
        
        display_name = self.icon_display_names.get(icon_type, icon_type.title())
        print(f"Placed {display_name} icon at {screen_pos}")
        return True
    
    def set_current_position(self, screen_pos: Tuple[int, int]):
        """Set your current standing position"""
        grid_pos = self._screen_to_grid(screen_pos)
        
        if not self._is_valid_grid_pos(grid_pos):
            return
        
        # Make sure the position is walkable
        x, y = grid_pos
        if self.grid[y][x] == 1:
            print(f"Cannot set position at blocked area {grid_pos}")
            return
        
        self.current_position = grid_pos
        print(f"Current position set to {grid_pos}")
        
        # Recalculate path if we have a destination
        if self.selected_destination:
            self.current_path = self.find_path_to_destination(self.selected_destination)
    
    def toggle_blocked_area(self, screen_pos: Tuple[int, int]):
        """Toggle blocked status of a grid cell"""
        grid_pos = self._screen_to_grid(screen_pos)
        
        if not self._is_valid_grid_pos(grid_pos):
            return
        
        # Don't block the entrance or current position
        if grid_pos == self.entrance_pos or grid_pos == self.current_position:
            return
        
        x, y = grid_pos
        if self.grid[y][x] == 0:
            # Block the cell
            self.grid[y][x] = 1
            self.blocked_areas.add(grid_pos)
            print(f"Blocked area at {grid_pos}")
        else:
            # Unblock the cell
            self.grid[y][x] = 0
            self.blocked_areas.discard(grid_pos)
            print(f"Unblocked area at {grid_pos}")
    
    def find_path_to_destination(self, destination_name: str) -> List[Tuple[int, int]]:
        """Find path from your current position to destination using A* algorithm"""
        # Find destination position
        target_pos = None
        for icon in self.icons.values():
            if icon.name == destination_name:
                target_pos = self._screen_to_grid(icon.position)
                break
        
        if not target_pos:
            print(f"Destination '{destination_name}' not found")
            return []
        
        return self._astar_pathfind(self.current_position, target_pos)
    
    def _astar_pathfind(self, start: Tuple[int, int], goal: Tuple[int, int]) -> List[Tuple[int, int]]:
        """A* pathfinding algorithm"""
        def heuristic(pos1: Tuple[int, int], pos2: Tuple[int, int]) -> float:
            return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])
        
        def get_neighbors(pos: Tuple[int, int]) -> List[Tuple[int, int]]:
            x, y = pos
            neighbors = []
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = x + dx, y + dy
                if (0 <= nx < self.grid_width and 0 <= ny < self.grid_height and 
                    self.grid[ny][nx] == 0):
                    neighbors.append((nx, ny))
            return neighbors
        
        # Initialize
        open_set = [start]
        closed_set = set()
        
        # Track nodes
        nodes = {}
        nodes[start] = PathNode(start[0], start[1], g_cost=0, h_cost=heuristic(start, goal))
        nodes[start].f_cost = nodes[start].h_cost
        
        while open_set:
            # Find node with lowest f_cost
            current_pos = min(open_set, key=lambda pos: nodes[pos].f_cost)
            open_set.remove(current_pos)
            closed_set.add(current_pos)
            
            # Check if we reached the goal
            if current_pos == goal:
                # Reconstruct path
                path = []
                current = nodes[current_pos]
                while current:
                    path.append((current.x, current.y))
                    current = current.parent
                return path[::-1]  # Reverse to get path from start to goal
            
            # Check neighbors
            for neighbor_pos in get_neighbors(current_pos):
                if neighbor_pos in closed_set:
                    continue
                
                # Calculate g_cost
                tentative_g = nodes[current_pos].g_cost + 1
                
                # Create node if it doesn't exist
                if neighbor_pos not in nodes:
                    nodes[neighbor_pos] = PathNode(
                        neighbor_pos[0], neighbor_pos[1],
                        h_cost=heuristic(neighbor_pos, goal)
                    )
                
                # Update if we found a better path
                if tentative_g < nodes[neighbor_pos].g_cost:
                    nodes[neighbor_pos].g_cost = tentative_g
                    nodes[neighbor_pos].f_cost = tentative_g + nodes[neighbor_pos].h_cost
                    nodes[neighbor_pos].parent = nodes[current_pos]
                    
                    if neighbor_pos not in open_set:
                        open_set.append(neighbor_pos)
        
        print(f"No path found from {start} to {goal}")
        return []  # No path found
    
    def toggle_floor_projection_window(self):
        """Toggle the separate floor projection window"""
        if self.floor_projection_window is None:
            # Create new window for floor projection
            self.floor_projection_window = pygame.display.set_mode((800, 600), pygame.NOFRAME)
            pygame.display.set_caption("Floor Projection")
            print("Floor projection window opened - Press F again to close")
        else:
            # Close floor projection window
            self.floor_projection_window = None
            # Restore main window
            self.screen = pygame.display.set_mode((1400, 800))
            pygame.display.set_caption("Live Camera Indoor Mapping with Custom Locations")
            print("Floor projection window closed")
    
    def update_floor_projection_window(self):
        """Update the floor projection window with just the map and icons"""
        if self.floor_projection_window is None:
            return
            
        # Fill with dark background
        self.floor_projection_window.fill((20, 20, 20))
        
        # Get window size
        window_width, window_height = self.floor_projection_window.get_size()
        
        # Calculate scaling to fit the map in the window
        map_width = 400
        map_height = 400
        scale_x = window_width / map_width
        scale_y = window_height / map_height
        scale = min(scale_x, scale_y) * 0.9  # 90% of available space
        
        scaled_width = int(map_width * scale)
        scaled_height = int(map_height * scale)
        
        # Center the map
        map_x = (window_width - scaled_width) // 2
        map_y = (window_height - scaled_height) // 2
        
        # Draw grid background
        cell_width = scaled_width // self.grid_width
        cell_height = scaled_height // self.grid_height
        
        for i in range(self.grid_height):
            for j in range(self.grid_width):
                x = map_x + j * cell_width
                y = map_y + i * cell_height
                color = (80, 80, 80) if self.grid[i][j] == 1 else (40, 40, 40)
                pygame.draw.rect(self.floor_projection_window, color, (x, y, cell_width, cell_height))
        
        # Draw path
        if len(self.current_path) > 1:
            scaled_path = []
            for px, py in self.current_path:
                screen_x = map_x + px * cell_width + cell_width // 2
                screen_y = map_y + py * cell_height + cell_height // 2
                scaled_path.append((screen_x, screen_y))
            
            if len(scaled_path) > 1:
                pygame.draw.lines(self.floor_projection_window, (0, 255, 0), False, scaled_path, 3)
        
        # Draw custom locations with larger icons for projection
        for location in self.custom_locations:
            grid_x, grid_y = location["grid_pos"]
            screen_x = map_x + grid_x * cell_width + cell_width // 2
            screen_y = map_y + grid_y * cell_height + cell_height // 2
            
            # Larger icons for floor projection
            icon_size = max(60, int(cell_width * 1.5))
            
            # Draw background circle
            pygame.draw.circle(self.floor_projection_window, (255, 255, 255), 
                             (screen_x, screen_y), icon_size // 2)
            pygame.draw.circle(self.floor_projection_window, (0, 0, 0), 
                             (screen_x, screen_y), icon_size // 2, 2)
            
            # Draw emoji
            emoji_font = pygame.font.Font(None, icon_size - 10)
            emoji_surface = emoji_font.render(location["emoji"], True, (0, 0, 0))
            emoji_rect = emoji_surface.get_rect(center=(screen_x, screen_y))
            self.floor_projection_window.blit(emoji_surface, emoji_rect)
        
        pygame.display.flip()
    
    def handle_event(self, event: pygame.event.Event):
        """Handle pygame events"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                self.mode = "navigate"
                print("Navigation mode")
            elif event.key == pygame.K_2:
                self.mode = "place_icon"
                print("Icon placement mode")
            elif event.key == pygame.K_3:
                self.mode = "block_area"
                print("Block area mode")
            elif event.key == pygame.K_4:
                self.mode = "set_position"
                print("Set current position mode")
            elif event.key == pygame.K_5:
                self.mode = "create_custom"
                self.custom_creation_active = True
                self.custom_name_input = ""
                self.custom_emoji_input = ""
                self.custom_input_phase = "name"
                print("Custom location creation mode")
                print("Step 1: Enter location name, then press ENTER")
                print("Step 2: Enter emoji icon, then press ENTER to create")
            elif event.key == pygame.K_h or event.key == pygame.K_F1:
                self.help_window_open = not self.help_window_open
                print(f"Help window {'opened' if self.help_window_open else 'closed'}")
            elif event.key == pygame.K_p:
                self.projection_mode = not self.projection_mode
                print(f"Projection mode {'ON - Clean view for display' if self.projection_mode else 'OFF - UI visible'}")
            elif event.key == pygame.K_f:
                self.toggle_floor_projection_window()
            elif event.key == pygame.K_r:
                # Reset blocked areas
                self.grid.fill(0)
                self.blocked_areas.clear()
                self.current_path.clear()
                print("Reset blocked areas")
            elif event.key == pygame.K_c:
                # Clear all icons
                self.icons.clear()
                self.current_path.clear()
                print("Cleared all icons")
            
            # Keyboard shortcuts for icon selection in place_icon mode
            if self.mode == "place_icon":
                icon_keys = {
                    pygame.K_f: "food",
                    pygame.K_r: "restroom", 
                    pygame.K_i: "info",
                    pygame.K_e: "exit",
                    pygame.K_b: "books",
                    pygame.K_o: "office",
                    pygame.K_p: "parking",
                    pygame.K_m: "medical"
                }
                if event.key in icon_keys:
                    self.selected_icon_type = icon_keys[event.key]
                    display_name = self.icon_display_names.get(self.selected_icon_type, self.selected_icon_type.title())
                    print(f"Selected icon: {display_name}")
            
            # Destination selection for navigation
            if self.mode == "navigate":
                dest_keys = {
                    pygame.K_f: "food",
                    pygame.K_r: "restroom",
                    pygame.K_i: "info", 
                    pygame.K_e: "exit",
                    pygame.K_b: "books",
                    pygame.K_o: "office",
                    pygame.K_p: "parking",
                    pygame.K_m: "medical"
                }
                if event.key in dest_keys:
                    destination = dest_keys[event.key]
                    self.selected_destination = destination
                    self.current_path = self.find_path_to_destination(destination)
                    display_name = self.icon_display_names.get(destination, destination.title())
                    if self.current_path:
                        print(f"Route to {display_name}: {len(self.current_path)} steps")
                    else:
                        print(f"No route to {display_name}")
            
            # Handle custom location creation text input
            elif self.mode == "create_custom" and self.custom_creation_active:
                if event.key == pygame.K_RETURN:
                    if self.custom_input_phase == "name" and self.custom_name_input.strip():
                        # Move to emoji input phase
                        self.custom_input_phase = "emoji"
                        print(f"Name: '{self.custom_name_input}' - Now enter an emoji for the icon:")
                    elif self.custom_input_phase == "emoji" and self.custom_emoji_input.strip():
                        # Create the location with both name and emoji
                        self._create_custom_location()
                elif event.key == pygame.K_BACKSPACE:
                    if self.custom_input_phase == "name":
                        self.custom_name_input = self.custom_name_input[:-1]
                    elif self.custom_input_phase == "emoji":
                        self.custom_emoji_input = self.custom_emoji_input[:-1]
                elif event.key == pygame.K_ESCAPE:
                    self.custom_creation_active = False
                    self.mode = "navigate"
                    self.custom_name_input = ""
                    self.custom_emoji_input = ""
                    self.custom_input_phase = "name"
                    print("Custom creation cancelled")
            
            # Close help window with ESC or H/F1
            if event.key == pygame.K_ESCAPE and self.help_window_open:
                self.help_window_open = False
        
        elif event.type == pygame.TEXTINPUT:
            # Handle text input for custom locations
            if self.mode == "create_custom" and self.custom_creation_active:
                if self.custom_input_phase == "name":
                    self.custom_name_input += event.text
                elif self.custom_input_phase == "emoji":
                    self.custom_emoji_input += event.text
        
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left click
                self.mouse_pos = event.pos
                
                # Check if help window is open
                if self.help_window_open:
                    # Check if click is outside help window to close it
                    help_width, help_height = 600, 500
                    help_x = (self.width - help_width) // 2
                    help_y = (self.height - help_height) // 2
                    help_rect = pygame.Rect(help_x, help_y, help_width, help_height)
                    
                    if not help_rect.collidepoint(event.pos):
                        self.help_window_open = False
                    return  # Don't process other clicks when help is open
                
                if self.mode == "place_icon" and self.selected_icon_type:
                    self.place_icon(event.pos, self.selected_icon_type)
                elif self.mode == "block_area":
                    self.toggle_blocked_area(event.pos)
                elif self.mode == "set_position":
                    self.set_current_position(event.pos)
        
        elif event.type == pygame.MOUSEMOTION:
            self.mouse_pos = event.pos
    
    def update(self, dt: float):
        """Update the mapping system"""
        # Update floor projection window if open
        self.update_floor_projection_window()
    
    def draw(self):
        """Render the mapping system"""
        # Clear screen
        self.screen.fill(self.colors['background'])
        
        # Draw camera feed if available
        self._draw_camera_feed()
        
        if self.projection_mode:
            # Projection mode - clean view for display/projection
            self._draw_projection_view()
        else:
            # Normal UI mode
            self._draw_ui_view()
    
    def _draw_projection_view(self):
        """Draw clean projection view without UI elements"""
        # Draw icons only
        self._draw_icons()
        
        # Draw current position (simplified)
        if self.current_position:
            pos_screen = self._grid_to_screen(self.current_position)
            pygame.draw.circle(self.screen, self.colors['current_position'], pos_screen, 15)
            pygame.draw.circle(self.screen, (255, 255, 255), pos_screen, 15, 3)
        
        # Draw path (simplified)
        self._draw_path()
        
        # Show projection mode indicator
        proj_text = "PROJECTION MODE - Press P to toggle"
        proj_surface = self.font_small.render(proj_text, True, (255, 255, 255, 200))
        proj_rect = proj_surface.get_rect(bottomright=(self.width - 10, self.height - 10))
        self.screen.blit(proj_surface, proj_rect)
    
    def _draw_ui_view(self):
        """Draw normal UI view with all elements"""
        # Draw grid
        self._draw_grid()
        
        # Draw blocked areas
        self._draw_blocked_areas()
        
        # Draw path
        self._draw_path()
        
        # Draw icons
        self._draw_icons()
        
        # Draw entrance
        self._draw_entrance()
        
        # Draw current position
        self._draw_current_position()
        
        # Draw UI
        self._draw_ui()
        
        # Draw help window (overlay)
        self._draw_help_window()
    
    def _draw_camera_feed(self):
        """Draw camera feed as background"""
        frame = self._get_camera_frame()
        if frame is not None:
            # Convert OpenCV frame to pygame surface
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame_surface = pygame.surfarray.make_surface(frame_rgb.swapaxes(0, 1))
            
            # Scale to fit screen
            frame_surface = pygame.transform.scale(frame_surface, (self.width, self.height))
            
            # Draw with some transparency to see overlays
            frame_surface.set_alpha(180)
            self.screen.blit(frame_surface, (0, 0))
    
    def _draw_grid(self):
        """Draw grid overlay"""
        # Draw vertical lines
        for x in range(0, self.width, self.grid_size):
            pygame.draw.line(self.screen, self.colors['grid'], 
                           (x, 0), (x, self.height), 1)
        
        # Draw horizontal lines  
        for y in range(0, self.height, self.grid_size):
            pygame.draw.line(self.screen, self.colors['grid'],
                           (0, y), (self.width, y), 1)
    
    def _draw_blocked_areas(self):
        """Draw blocked areas"""
        for grid_pos in self.blocked_areas:
            screen_pos = self._grid_to_screen(grid_pos)
            rect = pygame.Rect(
                screen_pos[0] - self.grid_size // 2,
                screen_pos[1] - self.grid_size // 2,
                self.grid_size, self.grid_size
            )
            pygame.draw.rect(self.screen, self.colors['blocked'], rect)
            pygame.draw.rect(self.screen, (255, 255, 255), rect, 2)
    
    def _draw_path(self):
        """Draw navigation path with arrows"""
        if len(self.current_path) < 2:
            return
        
        # Draw path lines
        screen_path = [self._grid_to_screen(pos) for pos in self.current_path]
        
        for i in range(len(screen_path) - 1):
            pygame.draw.line(self.screen, self.colors['path'],
                           screen_path[i], screen_path[i + 1], 4)
        
        # Draw arrows along the path
        for i in range(len(screen_path) - 1):
            start = screen_path[i]
            end = screen_path[i + 1]
            self._draw_arrow(start, end)
    
    def _draw_arrow(self, start: Tuple[int, int], end: Tuple[int, int]):
        """Draw an arrow from start to end position"""
        # Calculate direction
        dx = end[0] - start[0]
        dy = end[1] - start[1]
        
        if dx == 0 and dy == 0:
            return
        
        # Normalize
        length = (dx * dx + dy * dy) ** 0.5
        if length == 0:
            return
            
        dx /= length
        dy /= length
        
        # Arrow head position (closer to end)
        arrow_pos = (
            int(start[0] + dx * self.grid_size * 0.7),
            int(start[1] + dy * self.grid_size * 0.7)
        )
        
        # Arrow head points
        arrow_size = 8
        perp_x, perp_y = -dy, dx
        
        p1 = (
            int(arrow_pos[0] + dx * arrow_size),
            int(arrow_pos[1] + dy * arrow_size)
        )
        p2 = (
            int(arrow_pos[0] + perp_x * arrow_size * 0.5),
            int(arrow_pos[1] + perp_y * arrow_size * 0.5)
        )
        p3 = (
            int(arrow_pos[0] - perp_x * arrow_size * 0.5), 
            int(arrow_pos[1] - perp_y * arrow_size * 0.5)
        )
        
        pygame.draw.polygon(self.screen, self.colors['path'], [p1, p2, p3])
    
    def _draw_icons(self):
        """Draw placed icons with custom names"""
        for icon in self.icons.values():
            # Draw icon with a subtle glow effect
            icon_rect = icon.icon_surface.get_rect(center=icon.position)
            
            # Draw glow background
            glow_surface = pygame.Surface((40, 40), pygame.SRCALPHA)
            pygame.draw.circle(glow_surface, (255, 255, 255, 60), (20, 20), 20)
            glow_rect = glow_surface.get_rect(center=icon.position)
            self.screen.blit(glow_surface, glow_rect)
            
            # Draw main icon
            self.screen.blit(icon.icon_surface, icon_rect)
            
            # Only draw labels in UI mode, not projection mode
            if not self.projection_mode:
                # Draw custom name label with better styling
                display_name = self.icon_display_names.get(icon.name, icon.name.title())
                label_surface = self.font_small.render(display_name, True, self.colors['text'])
                label_rect = label_surface.get_rect(center=(icon.position[0], icon.position[1] + 35))
                
                # Enhanced background for label with rounded corners effect
                bg_rect = label_rect.copy()
                bg_rect.inflate(10, 6)
                pygame.draw.rect(self.screen, (0, 0, 0, 120), bg_rect)
                pygame.draw.rect(self.screen, self.colors['ui_bg'], bg_rect)
                pygame.draw.rect(self.screen, (255, 255, 255), bg_rect, 2)
                
                self.screen.blit(label_surface, label_rect)
    
    def _draw_entrance(self):
        """Draw entrance point"""
        entrance_screen = self._grid_to_screen(self.entrance_pos)
        pygame.draw.circle(self.screen, self.colors['entrance'], entrance_screen, 15)
        pygame.draw.circle(self.screen, (255, 255, 255), entrance_screen, 15, 3)
        
        # Label
        label_surface = self.font.render("ENTRANCE", True, self.colors['text'])
        label_rect = label_surface.get_rect(center=(entrance_screen[0], entrance_screen[1] + 30))
        
        bg_rect = label_rect.copy()
        bg_rect.inflate(6, 3)
        pygame.draw.rect(self.screen, self.colors['ui_bg'], bg_rect)
        
        self.screen.blit(label_surface, label_rect)
    
    def _draw_current_position(self):
        """Draw your current position indicator"""
        if self.current_position:
            pos_screen = self._grid_to_screen(self.current_position)
            
            # Draw animated pulsing circle for current position
            import time
            pulse = abs(int(time.time() * 3) % 60 - 30) / 30.0  # Pulse between 0 and 1
            radius = int(12 + pulse * 8)
            
            # Draw outer glow
            pygame.draw.circle(self.screen, (*self.colors['current_position'], 100), pos_screen, radius + 3)
            # Draw main circle
            pygame.draw.circle(self.screen, self.colors['current_position'], pos_screen, radius)
            # Draw white center
            pygame.draw.circle(self.screen, (255, 255, 255), pos_screen, radius - 3)
            # Draw person icon in center
            pygame.draw.circle(self.screen, (0, 0, 0), pos_screen, 4)
            
            # Label
            label_surface = self.font.render("YOU ARE HERE", True, self.colors['text'])
            label_rect = label_surface.get_rect(center=(pos_screen[0], pos_screen[1] - 35))
            
            bg_rect = label_rect.copy()
            bg_rect.inflate(6, 3)
            pygame.draw.rect(self.screen, self.colors['ui_bg'], bg_rect)
            
            self.screen.blit(label_surface, label_rect)
    
    def _draw_ui(self):
        """Draw user interface"""
        # Mode indicator
        mode_text = f"Mode: {self.mode.replace('_', ' ').title()}"
        mode_surface = self.font.render(mode_text, True, self.colors['text'])
        
        # Adjust UI size based on mode
        if self.mode == "create_custom" and self.custom_creation_active:
            ui_bg = pygame.Rect(10, 10, 400, 140)
        else:
            ui_bg = pygame.Rect(10, 10, 400, 120)
        pygame.draw.rect(self.screen, self.colors['ui_bg'], ui_bg)
        pygame.draw.rect(self.screen, (255, 255, 255), ui_bg, 2)
        
        self.screen.blit(mode_surface, (20, 20))
        
        # Instructions with icon names
        if self.mode == "create_custom" and self.custom_creation_active:
            if self.custom_input_phase == "name":
                instructions = [
                    "CREATE CUSTOM LOCATION - STEP 1/2",
                    "Enter location name, then press ENTER",
                    "ESC to cancel",
                    "",
                    f"Name: {self.custom_name_input}_",
                ]
            elif self.custom_input_phase == "emoji":
                instructions = [
                    "CREATE CUSTOM LOCATION - STEP 2/2",
                    "Enter emoji for icon, then press ENTER",
                    "ESC to cancel",
                    "",
                    f"Name: {self.custom_name_input}",
                    f"Emoji: {self.custom_emoji_input}_"
                ]
        else:
            instructions = [
                "1: Navigate  2: Place Icons  3: Block Areas  4: Set Position  5: Create Custom",
                "R: Reset blocks  C: Clear icons  H: Help  P: Projection Mode",
                "",
                "Quick Keys: F=Food  B=Books  R=Restroom  I=Info",
                "           E=Exit  O=Office  P=Parking  M=Medical",
                "Click to place icons, toggle blocks, or set position"
            ]
        
        for i, instruction in enumerate(instructions):
            if instruction:  # Skip empty lines
                text_surface = self.font_small.render(instruction, True, self.colors['text'])
                self.screen.blit(text_surface, (20, 45 + i * 15))
        
        # Current selection
        if self.mode == "place_icon" and self.selected_icon_type:
            display_name = self.icon_display_names.get(self.selected_icon_type, self.selected_icon_type.title())
            selection_text = f"Selected: {display_name}"
            selection_surface = self.font.render(selection_text, True, (0, 255, 0))
            self.screen.blit(selection_surface, (20, 115))
        
        elif self.mode == "navigate" and self.selected_destination:
            display_name = self.icon_display_names.get(self.selected_destination, self.selected_destination.title())
            dest_text = f"Route to: {display_name}"
            dest_surface = self.font.render(dest_text, True, (0, 255, 0))
            self.screen.blit(dest_surface, (20, 115))
    
    def _draw_help_window(self):
        """Draw the help window overlay"""
        if not self.help_window_open:
            return
        
        # Semi-transparent background
        help_overlay = pygame.Surface((self.width, self.height))
        help_overlay.set_alpha(180)
        help_overlay.fill((0, 0, 0))
        self.screen.blit(help_overlay, (0, 0))
        
        # Help window background
        help_width, help_height = 600, 500
        help_x = (self.width - help_width) // 2
        help_y = (self.height - help_height) // 2
        
        help_bg = pygame.Rect(help_x, help_y, help_width, help_height)
        pygame.draw.rect(self.screen, (40, 40, 60), help_bg)
        pygame.draw.rect(self.screen, (255, 255, 255), help_bg, 3)
        
        # Title
        title_surface = self.font.render("MAPPING SYSTEM HELP", True, (255, 255, 100))
        title_rect = title_surface.get_rect(center=(help_x + help_width//2, help_y + 25))
        self.screen.blit(title_surface, title_rect)
        
        # Help content
        help_text = [
            "MODES:",
            "  1 - Navigation: Find routes to destinations",
            "  2 - Place Icons: Add location markers",
            "  3 - Block Areas: Create obstacles/barriers",
            "  4 - Set Position: Mark where you are standing",
            "  5 - Create Custom: Design your own locations",
            "",
            "QUICK KEYS (in Place Icons or Navigation modes):",
            "  F - Food Court/Restaurant    B - Books/Library",
            "  R - Restroom/Bathroom        I - Information Desk",
            "  E - Exit                     O - Office",
            "  P - Parking                  M - Medical/First Aid",
            "",
            "CUSTOM LOCATION CREATION:",
            "  1. Press 5 to enter creation mode",
            "  2. Type location name (e.g. 'Conference Room A')",
            "  3. Press ENTER to continue to emoji selection",
            "  4. Type emoji symbol (e.g. 🏢, ☕, 🚗)",
            "  5. Press ENTER to create location",
            "  6. Click on map to place location",
            "",
            "OTHER CONTROLS:",
            "  Mouse Click - Place icons/toggle blocks/set position",
            "  P - Toggle Projection Mode (clean view for display)",
            "  F - Toggle Floor Projection Window (separate window)",
            "  R - Reset all blocked areas",
            "  C - Clear all icons", 
            "  H or F1 - Toggle this help window",
            "  ESC - Exit application",
            "",
            "Press H or F1 to close this help window"
        ]
        
        # Draw help text
        y_offset = help_y + 60
        for line in help_text:
            if line.startswith("MODES:") or line.startswith("QUICK KEYS:") or line.startswith("CUSTOM LOCATION:") or line.startswith("OTHER CONTROLS:"):
                color = (100, 255, 100)  # Green for section headers
                font = self.font
            elif line.strip() == "":
                y_offset += 8
                continue
            else:
                color = (255, 255, 255)  # White for normal text
                font = self.font_small
            
            text_surface = font.render(line, True, color)
            self.screen.blit(text_surface, (help_x + 20, y_offset))
            y_offset += 18
    
    def run(self):
        """Main run loop for the mapping system"""
        if not self.initialize():
            return
        
        clock = pygame.time.Clock()
        running = True
        
        print("Camera Mapping System started")
        print("Use number keys to switch modes, letter keys for actions")
        
        while running:
            dt = clock.tick(60) / 1000.0
            
            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    else:
                        self.handle_event(event)
                else:
                    self.handle_event(event)
            
            # Update
            self.update(dt)
            
            # Render
            self.draw()
            pygame.display.flip()
        
        # Cleanup
        if self.camera:
            self.camera.cleanup()
        pygame.quit()
        print("Mapping system shutdown complete")


# Module interface for launcher integration
class MappingModule:
    """Module interface for the launcher"""
    
    def __init__(self):
        self.name = "Live Camera Mapping"
        self.description = "Interactive pathfinding with live camera feed"
    
    def run(self):
        """Run the mapping system"""
        mapping_system = CameraMappingSystem()
        mapping_system.run()


# Create module instance
module = MappingModule()


def main():
    """Direct execution entry point"""
    mapping_system = CameraMappingSystem()
    mapping_system.run()


if __name__ == "__main__":
    main()
