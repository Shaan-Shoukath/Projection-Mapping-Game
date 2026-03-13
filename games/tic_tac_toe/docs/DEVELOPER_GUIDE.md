# Grid Tic-Tac-Toe - Developer Guide# Column Tic-Tac-Toe - Developer Guide# Tic-Tac-Toe Developer Guide



Technical documentation for the optimized grid-based tic-tac-toe game implementation.



## 🏗️ Architecture OverviewTechnical documentation for the optimized column-based tic-tac-toe game implementation.## 📋 Overview



The game consists of two main classes with a clean separation of concerns:Advanced development documentation for the hat-controlled tic-tac-toe module using centralized color recognition.



- **TicTacToeGame**: Core game logic (board state, win conditions, moves)## 🏗️ Architecture Overview

- **TicTacToeInterface**: UI and camera integration (pygame, OpenCV, color detection)

## 🏗️ Architecture

## 📁 File Structure

The game consists of two main classes with a clean separation of concerns:

```

games/tic_tac_toe/### Core Components

├── tic_tac_toe.py          # Main game implementation

└── docs/- **TicTacToeGame**: Core game logic (board state, win conditions, moves)

    ├── USER_GUIDE.md       # Player instructions

    └── DEVELOPER_GUIDE.md  # This file- **TicTacToeInterface**: UI and camera integration (pygame, OpenCV, color detection)#### TicTacToeGame Class

```

- **Purpose**: Game logic and state management

## 🎮 Core Classes

## 📁 File Structure- **Key Methods**:

### TicTacToeGame Class

  - `process_color_detections()`: Converts color detections to moves

Handles pure game logic without UI dependencies.

```  - `make_move()`: Executes player moves with validation

```python

class TicTacToeGame:games/tic_tac_toe/  - `check_winner()`: Determines game completion

    def __init__(self, player_colors: List[Color])

    def get_grid_position_from_coordinates(self, x: int, y: int, width: int, height: int) -> tuple├── tic_tac_toe.py          # Main game implementation  - `get_confirmation_progress()`: Visual feedback for move confirmation

    def make_move(self, row: int, col: int) -> bool

    def check_winner(self) -> bool└── docs/

    def is_board_full(self) -> bool

    def reset(self)    ├── USER_GUIDE.md       # Player instructions#### TicTacToeApp Class

```

    └── DEVELOPER_GUIDE.md  # This file- **Purpose**: Pygame rendering and user interface

#### Key Features

- **Board State**: 3x3 array with None/X/O values```- **Features**:

- **Player Management**: Automatic turn alternation

- **Win Detection**: Checks rows, columns, diagonals  - Dual window system (game board + camera feed)

- **Grid Mapping**: Converts x,y coordinates to grid positions

- **Move Validation**: Ensures legal moves and empty positions## 🎮 Core Classes  - Real-time progress indicators



#### Board Representation  - Grid overlay visualization

```python

# Internal board structure### TicTacToeGame Class  - Player status display

self.board = [

    [None, None, None],  # Row 0 (top)

    [None, None, None],  # Row 1 (middle)

    [None, None, None]   # Row 2 (bottom)Handles pure game logic without UI dependencies.### Color Recognition Integration

]

Uses centralized `ColorRecognizer` from root directory:

# Grid-based placement - direct position mapping

# Symbols placed exactly where detected```python```python

```

class TicTacToeGame:from color_recognizer import ColorRecognizer, Color, ColorDetection

### TicTacToeInterface Class

    def __init__(self, player_colors: List[Color])

Manages UI, camera, and user interaction.

    def get_column_from_x(self, x: int, width: int) -> int# Setup for 3x3 grid

```python

class TicTacToeInterface:    def make_move(self, column: int) -> boolself.color_recognizer.configure_grid(3, 3, 640, 480)

    def __init__(self)

    def run_color_selection(self) -> bool    def check_winner(self) -> bool

    def run_game(self) -> bool

    def process_detections(self, detections: List[Detection])    def is_board_full(self) -> bool# Color to player mapping

    def display_camera_feed(self, detections: List[Detection])

    def draw_game_board(self)    def reset(self)self.color_to_player = {

```

```    Color.RED: Player.X,

#### Key Components

- **Color Selection UI**: Interactive color picker    Color.BLUE: Player.O

- **Camera Integration**: Real-time color detection

- **Timer System**: 2-second confirmation for moves#### Key Features}

- **Dual Display**: Pygame board + OpenCV camera feed

- **Board State**: 3x3 array with None/X/O values```

## 🔧 Technical Implementation

- **Player Management**: Automatic turn alternation

### Color Detection Integration

- **Win Detection**: Checks rows, columns, diagonals### Move Confirmation System

#### Setup Phase

```python- **Column Mapping**: Converts x-coordinate to column index- **Buffer-based**: Collects detections over time

# Initialize color recognition

self.color_recognizer = ColorRecognizer()- **Move Validation**: Ensures legal moves only- **Confirmation Time**: 2 seconds of consistent detection

self.camera_width = 640   # Square resolution

self.camera_height = 640- **Stability Check**: Requires 10+ detections spanning 80% of confirmation time



# Create active colors filter#### Board Representation- **Visual Feedback**: Progress bars show confirmation status

active_colors = {color: (color in self.selected_colors) for color in Color}

``````python



#### Detection Loop# Internal board structure## 🎯 Game Logic

```python

# Main game loopself.board = [

while self.state == "game":

    # Get filtered detections (only selected colors)    [None, None, None],  # Row 0 (top)### Grid Mapping

    detections = self.color_recognizer.get_detections(active_colors)

        [None, None, None],  # Row 1 (middle)```python

    # Process for gameplay

    self.process_detections(detections)    [None, None, None]   # Row 2 (bottom)def get_grid_position(self, x: int, y: int, screen_width: int, screen_height: int):

    

    # Update displays]    """Convert camera coordinates to game grid position"""

    self.display_camera_feed(detections)

    self.draw_game_board()    grid_x = (screen_width - self.grid_size) // 2

```

# Column-based placement (Connect Four style)    grid_y = (screen_height - self.grid_size) // 2

### Grid-Based Placement System

# Symbols drop to lowest available row in column    

#### Detection Tracking

```python```    if (grid_x <= x <= grid_x + self.grid_size and 

def process_detections(self, detections: List[Detection]):

    current_time = time.time()        grid_y <= y <= grid_y + self.grid_size):

    current_color = self.game.player_colors[self.game.current_player]

    ### TicTacToeInterface Class        col = (x - grid_x) // self.cell_size

    # Filter detections for current player only

    player_detections = [d for d in detections if d.color == current_color]        row = (y - grid_y) // self.cell_size

    

    if player_detections:Manages UI, camera, and user interaction.        return (row, col) if 0 <= row < 3 and 0 <= col < 3 else None

        # Use largest detection (most confident)

        detection = max(player_detections, key=lambda d: d.area)```

        

        # Convert to grid position```python

        row, col = self.game.get_grid_position_from_coordinates(

            detection.x, detection.y, self.camera_width, self.camera_height)class TicTacToeInterface:### Detection Processing

        

        grid_pos = (row, col)    def __init__(self)1. **Filter by Color**: Only process RED and BLUE detections

        

        # Timer management    def run_color_selection(self) -> bool2. **Player Validation**: Check if detection matches current player

        if grid_pos not in self.detection_timer:

            self.detection_timer[grid_pos] = current_time    def run_game(self) -> bool3. **Grid Validation**: Ensure position is within valid game grid

        

        # Check if ready to place (2 second delay)    def process_detections(self, detections: List[Detection])4. **Occupancy Check**: Verify cell is not already taken

        if current_time - self.detection_timer[grid_pos] >= self.placement_delay:

            if self.game.make_move(row, col):    def display_camera_feed(self, detections: List[Detection])5. **Buffer Update**: Add to confirmation buffer

                self.detection_timer.clear()

    else:    def draw_game_board(self)6. **Confirmation Check**: Evaluate if move should be executed

        # No valid detection - clear all timers

        self.detection_timer.clear()```

```

### Win Detection

#### Grid Mapping Algorithm

```python#### Key ComponentsStandard tic-tac-toe rules:

def get_grid_position_from_coordinates(self, x: int, y: int, width: int, height: int) -> tuple:

    """Convert x,y coordinates to grid position (row, col)"""- **Color Selection UI**: Interactive color picker- **Rows**: Three in a row horizontally

    col = min(2, max(0, x * 3 // width))

    row = min(2, max(0, y * 3 // height))- **Camera Integration**: Real-time color detection- **Columns**: Three in a row vertically  

    return (row, col)

- **Timer System**: 2-second confirmation for moves- **Diagonals**: Three in a row diagonally

# Grid boundaries for 640x640 resolution:

# Row 0: y = 0-212    (Top)- **Dual Display**: Pygame board + OpenCV camera feed- **Tie**: All cells filled with no winner

# Row 1: y = 213-425  (Middle)

# Row 2: y = 426-639  (Bottom)

# Col 0: x = 0-212    (Left)

# Col 1: x = 213-425  (Center)## 🔧 Technical Implementation## 🎨 Rendering System

# Col 2: x = 426-639  (Right)

```



## 🎨 UI Implementation### Color Detection Integration### Dual Window Architecture



### Pygame Game Board```python



#### Display Layout#### Setup Phase# Game Board Window (for projection)

```python

def draw_game_board(self):```pythonself.game_screen = pygame.display.set_mode(self.game_window_size)

    # Board dimensions

    board_size = 300# Initialize color recognition

    board_x = (self.screen_width - board_size) // 2

    board_y = 50self.color_recognizer = ColorRecognizer()# Camera Feed Window (OpenCV)

    cell_size = board_size // 3  # 100px per cell

    self.camera_width = 640   # Square resolutioncv2.imshow("Hat Detection", frame)

    # Draw grid lines

    for i in range(4):self.camera_height = 640```

        # Vertical and horizontal lines

        pygame.draw.line(self.screen, WHITE, ...)

    

    # Draw X/O symbols# Create active colors filter### Visual Elements

    for row in range(3):

        for col in range(3):active_colors = {color: (color in self.selected_colors) for color in Color}- **Grid Lines**: 3x3 tic-tac-toe grid with thick borders

            symbol = self.game.board[row][col]

            if symbol:```- **X/O Symbols**: Large colored text (red X, blue O)

                # Render text at cell center

                ...- **Progress Bars**: Green confirmation progress indicators

```

#### Detection Loop- **Status Text**: Current player and game state

#### Color Selection Interface

```python```python- **Instructions**: Dynamic help text

def draw_color_selection(self):

    # Color button layout# Main game loop

    colors = [Color.RED, Color.BLUE, Color.GREEN, Color.YELLOW, Color.ORANGE]

    button_width = 120while self.state == "game":### Color Scheme

    

    for i, color in enumerate(colors):    # Get filtered detections (only selected colors)```python

        x = start_x + i * 140

        y = 300    detections = self.color_recognizer.get_detections(active_colors)# Optimized for projection mapping

        

        # Draw button with selection indicator    self.WHITE = (255, 255, 255)    # High contrast background

        if color in self.selected_colors:

            pygame.draw.rect(screen, color_rgb, rect, 5)  # Border only    # Process for gameplayself.BLACK = (0, 0, 0)          # Grid lines and text

        else:

            pygame.draw.rect(screen, color_rgb, rect)     # Filled    self.process_detections(detections)self.RED = (255, 0, 0)          # Player X

```

    self.BLUE = (0, 0, 255)         # Player O

### OpenCV Camera Display

    # Update displaysself.GREEN = (0, 255, 0)        # Confirmation progress

#### Real-Time Overlay

```python    self.display_camera_feed(detections)```

def display_camera_feed(self, detections: List[Detection]):

    frame = self.color_recognizer.get_current_frame()    self.draw_game_board()

    

    # Add grid overlay (3x3 tic-tac-toe grid)```## ⚙️ Configuration

    display_frame = self.color_recognizer.draw_tic_tac_toe_grid(frame.copy())

    

    # Add detection markers

    display_frame = self.color_recognizer.draw_detections_on_frame(display_frame, detections)### Timer-Based Placement System### Detection Parameters

    

    # Add timer displays```python

    for i, (grid_pos, start_time) in enumerate(self.detection_timer.items()):

        remaining = self.placement_delay - (time.time() - start_time)#### Detection Tracking# Move confirmation settings

        if remaining > 0:

            row, col = grid_pos```pythonself.confirmation_time = 2.0      # Seconds for move confirmation

            timer_text = f"({row},{col}): {remaining:.1f}s"

            cv2.putText(display_frame, timer_text, (10, 30 + i * 25), def process_detections(self, detections: List[Detection]):detection_threshold = 10          # Minimum detections needed

                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

        current_time = time.time()stability_threshold = 0.8         # Time span requirement

    # Show current player info

    current_color = self.game.player_colors[self.game.current_player]    current_color = self.game.player_colors[self.game.current_player]

    player_text = f"Current: {self.game.current_player} ({current_color.value})"

    cv2.putText(display_frame, player_text, (10, display_frame.shape[0] - 20),     # Grid configuration

               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

        # Filter detections for current player onlyself.grid_size = 450             # Total grid size in pixels

    cv2.imshow("Tic-Tac-Toe Camera", display_frame)

```    player_detections = [d for d in detections if d.color == current_color]self.cell_size = 150             # Individual cell size



## ⚡ Performance Optimizations    ```



### Memory Management    if player_detections:

- **Object Reuse**: Reuse numpy arrays and pygame surfaces

- **Selective Processing**: Only detect active colors        # Use largest detection (most confident)### Color Recognition Settings

- **Efficient Filtering**: Single pass through detections

- **Timer Cleanup**: Clear unused timers immediately        detection = max(player_detections, key=lambda d: d.area)```python



### CPU Optimization        column = self.game.get_column_from_x(detection.x, self.camera_width)# Centralized color ranges (in color_recognizer.py)

- **30 FPS Cap**: Balanced performance vs responsiveness

- **Minimal Allocations**: Reduce garbage collection pressure        Color.RED: [

- **Direct Drawing**: Skip unnecessary intermediate steps

- **Grid Calculations**: Efficient coordinate mapping        # Timer management    {'lower': np.array([0, 50, 50]), 'upper': np.array([10, 255, 255])},



### Code Improvements Made        if column not in self.detection_timer:    {'lower': np.array([170, 50, 50]), 'upper': np.array([180, 255, 255])}

```python

# Before: Column-based dropping system            self.detection_timer[column] = current_time],

def get_column_from_x(self, x: int, width: int) -> int:

    return min(2, max(0, x // (width // 3)))        Color.BLUE: [



# After: Direct grid positioning        # Check if ready to place (2 second delay)    {'lower': np.array([100, 50, 50]), 'upper': np.array([130, 255, 255])}

def get_grid_position_from_coordinates(self, x: int, y: int, width: int, height: int) -> tuple:

    col = min(2, max(0, x * 3 // width))        if current_time - self.detection_timer[column] >= self.placement_delay:]

    row = min(2, max(0, y * 3 // height))

    return (row, col)            if self.game.make_move(column):```



# Before: Column-only detection timers                self.detection_timer.clear()

self.detection_timer: Dict[int, float] = {}  # Column index

    else:### Performance Settings

# After: Grid position detection timers  

self.detection_timer: Dict[tuple, float] = {}  # (row, col) tuples        # No valid detection - clear all timers```python

```

        self.detection_timer.clear()# Frame rates

## 🧪 Testing and Debugging

```game_fps = 60                    # Pygame rendering

### Manual Testing Checklist

- [ ] Color selection works for all combinationscamera_fps = 30                  # OpenCV processing

- [ ] Timer starts when object detected in grid square

- [ ] Timer clears when object removed#### Column Mapping Algorithm

- [ ] Placement occurs after 2 seconds in correct position

- [ ] Win detection works for all directions```python# Threading configuration

- [ ] Reset functionality clears state

- [ ] Camera displays grid overlay properlydef get_column_from_x(self, x: int, width: int) -> int:self.color_recognizer.start()    # Separate camera thread

- [ ] Multiple objects handled correctly

    """Convert x coordinate to column index"""```

### Debug Mode

```python    column_width = width // 3  # 640 / 3 = ~213 pixels per column

# Add debug prints to detection processing

def process_detections(self, detections: List[Detection]):    return min(2, max(0, x // column_width))## 🔧 Customization Options

    print(f"Detections: {len(detections)}")

    for d in detections:

        row, col = self.game.get_grid_position_from_coordinates(d.x, d.y, 640, 640)

        print(f"  {d.color.value} at ({d.x}, {d.y}) -> Grid({row},{col}) area={d.area}")# Column boundaries for 640px width:### Adding New Colors

    

    current_color = self.game.player_colors[self.game.current_player]# Column 0: x = 0-2121. **Define Color**: Add to `Color` enum in `color_recognizer.py`

    print(f"Looking for: {current_color.value}")

```# Column 1: x = 213-425  2. **HSV Ranges**: Configure color detection ranges



### Grid Position Testing# Column 2: x = 426-6393. **Player Mapping**: Update `color_to_player` dictionary

```python

def test_grid_mapping():```4. **Visual Style**: Add appropriate rendering colors

    """Test coordinate to grid conversion accuracy"""

    test_cases = [

        ((100, 100), (0, 0)),    # Top-left

        ((320, 100), (0, 1)),    # Top-center## 🎨 UI Implementation### Modifying Grid Size

        ((500, 100), (0, 2)),    # Top-right

        ((100, 320), (1, 0)),    # Middle-left```python

        ((320, 320), (1, 1)),    # Center

        ((500, 320), (1, 2)),    # Middle-right### Pygame Game Board# Change to 4x4 or other sizes

        ((100, 500), (2, 0)),    # Bottom-left

        ((320, 500), (2, 1)),    # Bottom-centerself.color_recognizer.configure_grid(4, 4, 640, 480)

        ((500, 500), (2, 2)),    # Bottom-right

    ]#### Display Layout

    

    for (x, y), expected in test_cases:```python# Update game logic

        result = get_grid_position_from_coordinates(x, y, 640, 640)

        status = "✅" if result == expected else "❌"def draw_game_board(self):self.board = [[None for _ in range(4)] for _ in range(4)]

        print(f"{status} ({x},{y}) -> {result} (expected {expected})")

```    # Board dimensions```



## 🔧 Customization Options    board_size = 300



### Game Rules Modifications    board_x = (self.screen_width - board_size) // 2### Adjusting Confirmation Time



#### Change Timer Duration    board_y = 50```python

```python

class TicTacToeInterface:    cell_size = board_size // 3  # 100px per cell# Faster confirmation (1 second)

    def __init__(self):

        # Modify placement delay    self.confirmation_time = 1.0

        self.placement_delay = 1.5  # Faster (1.5 seconds)

        # self.placement_delay = 3.0  # Slower (3 seconds)    # Draw grid lines

```

    for i in range(4):# More stable confirmation (3 seconds)

#### Add Larger Grid Size

```python        # Vertical and horizontal linesself.confirmation_time = 3.0

# For 4x4 or 5x5 grids, modify grid calculations

def get_grid_position_from_coordinates(self, x: int, y: int, width: int, height: int, grid_size: int = 3) -> tuple:        pygame.draw.line(self.screen, WHITE, ...)```

    col = min(grid_size-1, max(0, x * grid_size // width))

    row = min(grid_size-1, max(0, y * grid_size // height))    

    return (row, col)

    # Draw X/O symbols## 🐛 Debugging and Troubleshooting

# Update board initialization

self.board = [[None for _ in range(grid_size)] for _ in range(grid_size)]    for row in range(3):

```

        for col in range(3):### Debug Mode

#### Modify Detection Sensitivity

```python            symbol = self.game.board[row][col]```python

# In detect_colors_in_frame method

# Change minimum area threshold            if symbol:# Enable debug output

if area > 300:  # More sensitive (smaller objects)

# if area > 1000:  # Less sensitive (larger objects only)                # Render text at cell centerimport os

```

                ...os.environ['DEBUG'] = '1'

### UI Customization

```

#### Grid Visualization Options

```python# Color recognizer debug features

def draw_tic_tac_toe_grid(self, frame: np.ndarray, style: str = "standard") -> np.ndarray:

    height, width = frame.shape[:2]#### Color Selection Interfacerecognizer.add_callback(lambda detections: print(f"Detections: {len(detections)}"))

    

    if style == "thick":```python```

        line_thickness = 4

        line_color = (255, 255, 0)  # Yellow linesdef draw_color_selection(self):

    elif style == "dotted":

        # Draw dotted grid lines    # Color button layout### Common Issues

        for i in range(1, 3):

            for j in range(0, width, 20):    colors = [Color.RED, Color.BLUE, Color.GREEN, Color.YELLOW, Color.ORANGE]

                cv2.circle(frame, (i * width // 3, j), 2, (255, 255, 255), -1)

    else:  # standard    button_width = 120#### Poor Hat Detection

        line_thickness = 2

        line_color = (255, 255, 255)  # White lines    - **Lighting**: Ensure even, bright illumination

    

    # Draw grid with selected style    for i, color in enumerate(colors):- **Background**: Remove other red/blue objects

    ...

```        x = start_x + i * 140- **Hat Quality**: Use solid-colored hats without patterns



#### Position Indicators        y = 300- **Camera Position**: Position camera for clear view of play area

```python

def add_position_labels(self, frame: np.ndarray) -> np.ndarray:        

    """Add (row,col) labels to each grid square"""

    height, width = frame.shape[:2]        # Draw button with selection indicator#### Move Confirmation Problems

    cell_width = width // 3

    cell_height = height // 3        if color in self.selected_colors:```python

    

    for row in range(3):            pygame.draw.rect(screen, color_rgb, rect, 5)  # Border only# Adjust sensitivity

        for col in range(3):

            x = col * cell_width + cell_width // 2        else:self.confirmation_time = 1.5      # Reduce for faster moves

            y = row * cell_height + cell_height // 2

            label = f"({row},{col})"            pygame.draw.rect(screen, color_rgb, rect)     # Filleddetection_threshold = 5           # Lower threshold for easier confirmation

            cv2.putText(frame, label, (x-30, y), cv2.FONT_HERSHEY_SIMPLEX, 

                       0.5, (200, 200, 200), 1)```

    

    return frame# Debug confirmation buffer

```

### OpenCV Camera Displayprint(f"Buffer size: {len(self.detection_buffer)}")

## 🚀 Extension Ideas

print(f"Position groups: {position_groups}")

### New Game Modes

1. **Speed Grid**: 1-second timer for rapid gameplay#### Real-Time Overlay```

2. **Giant Grid**: 4x4 or 5x5 board with more strategy

3. **Team Mode**: 2v2 with 4 different colors```python

4. **AI Opponent**: Computer player using grid analysis

def display_camera_feed(self, detections: List[Detection]):#### Performance Issues

### Advanced Features

1. **Gesture Recognition**: Hand tracking for additional controls    frame = self.color_recognizer.get_current_frame()```python

2. **Voice Commands**: Audio feedback and control

3. **Statistics Tracking**: Win/loss records, position analytics    # Optimize camera processing

4. **Replay System**: Record and analyze games

5. **Network Multiplayer**: Remote play capabilities    # Add grid overlay (3x3 tic-tac-toe grid)self.color_recognizer.min_contour_area = 1000  # Larger minimum area



### Technical Enhancements    display_frame = self.color_recognizer.draw_tic_tac_toe_grid(frame.copy())frame = cv2.resize(frame, (320, 240))          # Lower resolution

1. **Multi-Camera Support**: Different angles for better detection

2. **Projection Mapping**: Display game board on physical surface      ```

3. **Depth Detection**: 3D positioning with stereo cameras

4. **Machine Learning**: Adaptive color detection based on environment    # Add detection markers



## 📚 API Reference    display_frame = self.color_recognizer.draw_detections_on_frame(display_frame, detections)## 🧪 Testing and Validation



### Game State Access    

```python

# Access current game state    # Add timer displays### Unit Testing

game = interface.game

    for column, start_time in self.detection_timer.items():```python

# Check specific board position

symbol = game.board[row][col]  # Returns None, 'X', or 'O'        remaining = self.placement_delay - (time.time() - start_time)import unittest



# Get current player        timer_text = f"Col {column}: {remaining:.1f}s"

current_player = game.current_player  # Returns 'X' or 'O'

        cv2.putText(display_frame, timer_text, ...)class TestTicTacToeGame(unittest.TestCase):

# Check game status

is_over = game.game_over        def setUp(self):

winner = game.winner  # Returns 'X', 'O', or None

```    # Show current player info        self.game = TicTacToeGame()



### Grid Conversion Utilities    current_color = self.game.player_colors[self.game.current_player]    

```python

# Convert detection coordinates to grid position    player_text = f"Current: {self.game.current_player} ({current_color.value})"    def test_grid_position(self):

row, col = game.get_grid_position_from_coordinates(detection.x, detection.y, 640, 640)

    cv2.putText(display_frame, player_text, ...)        pos = self.game.get_grid_position(300, 300, 600, 600)

# Test if position is valid

def is_valid_position(row: int, col: int) -> bool:            self.assertIsNotNone(pos)

    return 0 <= row <= 2 and 0 <= col <= 2

    cv2.imshow("Tic-Tac-Toe Camera", display_frame)    

# Test if position is empty

def is_empty_position(game, row: int, col: int) -> bool:```    def test_make_move(self):

    return game.board[row][col] is None

```        result = self.game.make_move(1, 1)



### Camera Integration## ⚡ Performance Optimizations        self.assertTrue(result)

```python

# Access color recognizer        self.assertEqual(self.game.board[1][1], Player.X)

recognizer = interface.color_recognizer

### Memory Management```

# Get raw detections for all colors

all_detections = recognizer.get_detections()- **Object Reuse**: Reuse numpy arrays and pygame surfaces



# Get filtered detections for selected colors only- **Selective Processing**: Only detect active colors### Integration Testing

active_colors = {Color.RED: True, Color.BLUE: True, Color.GREEN: False, ...}

filtered = recognizer.get_detections(active_colors)- **Efficient Filtering**: Single pass through detections1. **Camera Detection**: Test hat recognition accuracy



# Manual frame processing- **Timer Cleanup**: Clear unused timers immediately2. **Grid Mapping**: Verify coordinate conversion

frame = recognizer.get_current_frame()

detections = recognizer.detect_colors_in_frame(frame, active_colors)3. **Move Confirmation**: Test confirmation timing

```

### CPU Optimization4. **Win Detection**: Validate game completion logic

## 🐛 Common Issues and Solutions

- **30 FPS Cap**: Balanced performance vs responsiveness5. **UI Rendering**: Check visual elements display correctly

### Detection Problems

```python- **Minimal Allocations**: Reduce garbage collection pressure

# Issue: Objects detected in wrong grid square

# Solution: Verify camera is positioned correctly and grid overlay is accurate- **Direct Drawing**: Skip unnecessary intermediate steps### Performance Benchmarks



# Issue: Timer not starting for certain positions  - **Cached Calculations**: Reuse column width calculations- **Target FPS**: 60 FPS game rendering, 30 FPS camera

# Solution: Check object size and lighting in that grid area

- **Memory Usage**: <50MB for game module

# Issue: Multiple rapid detections

# Solution: Increase minimum area threshold or improve object stability### Code Improvements Made- **Detection Latency**: <100ms from hat to detection



# Issue: Grid boundaries seem off```python- **Confirmation Time**: 2 seconds ±200ms

# Solution: Verify 640x640 resolution and grid drawing accuracy

```# Before: Complex threading system with multiple detection loops



### Coordinate Mapping Issues# After: Simple direct detection in main loop## 🚀 Advanced Features

```python

def debug_coordinate_mapping():

    """Debug grid position calculations"""

    # Test all 9 positions# Before: All 6 colors always processed### Multi-Player Support

    positions = [

        (107, 107), (320, 107), (533, 107),  # Top row# After: Only selected 2 colors processed```python

        (107, 320), (320, 320), (533, 320),  # Middle row  

        (107, 533), (320, 533), (533, 533)   # Bottom row# Extend for 3+ players

    ]

    # Before: Multiple redundant timer systemsclass Player(Enum):

    for i, (x, y) in enumerate(positions):

        row, col = get_grid_position_from_coordinates(x, y, 640, 640)# After: Single efficient timer dictionary    X = "X"

        expected_row = i // 3

        expected_col = i % 3    O = "O" 

        print(f"Position {i}: ({x},{y}) -> ({row},{col}) Expected: ({expected_row},{expected_col})")

```# Before: Excessive error handling and logging    Z = "Z"  # Green hat player



### Performance Issues# After: Essential error handling only

```python

# Issue: Lag between detection and placement```# Add color mapping

# Solution: Reduce timer delay or optimize detection pipeline

Color.GREEN: Player.Z

# Issue: Memory usage climbing over time

# Solution: Ensure proper cleanup of detection timers and frames## 🧪 Testing and Debugging```



# Issue: Camera feed stuttering

# Solution: Close other applications using camera, check USB bandwidth

```### Manual Testing Checklist### Custom Win Conditions



## 📄 License and Contributing- [ ] Color selection works for all combinations```python



### Code Style- [ ] Timer starts when object detecteddef check_custom_winner(self):

- Follow PEP 8 Python style guidelines

- Use type hints for function parameters and returns- [ ] Timer clears when object removed    """Custom win logic - diagonal only"""

- Add docstrings for all public methods

- Keep functions focused and single-purpose- [ ] Placement occurs after 2 seconds    # Only check diagonals for faster games



### Contributing Guidelines- [ ] Win detection works for all directions    if (self.board[0][0] == self.board[1][1] == self.board[2][2] 

1. Test thoroughly with different camera setups and grid positions

2. Ensure backward compatibility with existing game saves/settings- [ ] Reset functionality clears state        and self.board[0][0] is not None):

3. Add appropriate error handling and user feedback

4. Update documentation for any API changes- [ ] Camera displays properly        return True

5. Verify grid mapping accuracy across different resolutions

- [ ] Multiple objects handled correctly    return False

---

```

**🛠️ Ready to extend the grid game?** Use this guide to build amazing new features with precise positioning!
### Debug Mode

```python### AI Opponent

# Add debug prints to detection processing```python

def process_detections(self, detections: List[Detection]):class AIPlayer:

    print(f"Detections: {len(detections)}")    def get_best_move(self, board):

    for d in detections:        """Simple AI using minimax algorithm"""

        print(f"  {d.color.value} at ({d.x}, {d.y}) area={d.area}")        # Implementation for computer opponent

            pass

    current_color = self.game.player_colors[self.game.current_player]```

    print(f"Looking for: {current_color.value}")

```## 📚 API Reference



### Performance Monitoring### TicTacToeGame Methods

```python```python

import timedef reset()                              # Reset game state

def make_move(row: int, col: int) -> bool  # Execute move

class PerformanceMonitor:def check_winner() -> bool               # Check for win condition

    def __init__(self):def is_board_full() -> bool             # Check for tie condition

        self.frame_times = []def process_color_detections(detections, width, height)  # Handle camera input

    ```

    def start_frame(self):

        self.frame_start = time.time()### TicTacToeApp Methods

    ```python

    def end_frame(self):def start() -> bool                      # Initialize and start application

        frame_time = time.time() - self.frame_startdef stop()                              # Clean shutdown

        self.frame_times.append(frame_time)def render_game()                       # Update game display

        if len(self.frame_times) % 60 == 0:  # Every 2 seconds at 30fpsdef show_camera_feed(detections)        # Update camera window

            avg_time = sum(self.frame_times[-60:]) / 60```

            fps = 1.0 / avg_time if avg_time > 0 else 0

            print(f"Average FPS: {fps:.1f}")## 🔗 Dependencies and Integration

```

### Required Imports

## 🔧 Customization Options```python

import pygame                    # UI framework

### Game Rules Modificationsimport cv2                      # Camera display

import numpy as np              # Mathematical operations

#### Change Timer Durationfrom color_recognizer import *  # Centralized detection

```python```

class TicTacToeInterface:

    def __init__(self):### Module Interface

        # Modify placement delay```python

        self.placement_delay = 1.5  # Faster (1.5 seconds)class TicTacToeModule:

        # self.placement_delay = 3.0  # Slower (3 seconds)    def __init__(self):

```        self.name = "Hat-Controlled Tic-Tac-Toe"

        self.description = "Play tic-tac-toe using red and blue hats"

#### Add More Colors    

```python    def run(self):

# In color_detection/recognizer.py        app = TicTacToeApp()

class Color(Enum):        app.start()

    RED = "red"

    BLUE = "blue"# Required for launcher discovery

    GREEN = "green"module = TicTacToeModule()

    YELLOW = "yellow"```

    ORANGE = "orange"

    PURPLE = "purple"  # Add new color---

    

# Add HSV ranges*This developer guide provides comprehensive technical documentation for extending and customizing the hat-controlled tic-tac-toe module.*
self.color_ranges = {
    # ... existing colors ...
    Color.PURPLE: [(np.array([130, 100, 50]), np.array([160, 255, 255))],
}
```

#### Modify Detection Sensitivity
```python
# In detect_colors_in_frame method
# Change minimum area threshold
if area > 300:  # More sensitive (smaller objects)
# if area > 1000:  # Less sensitive (larger objects only)
```

### UI Customization

#### Change Colors and Fonts
```python
class TicTacToeInterface:
    def __init__(self):
        # Modify UI colors
        self.BLACK = (0, 0, 0)
        self.WHITE = (255, 255, 255)
        self.BLUE = (100, 150, 255)  # Custom blue
        
        # Change fonts
        self.font_large = pygame.font.Font("arial.ttf", 48)  # Custom font
```

#### Resize Windows
```python
def __init__(self):
    # Change pygame window size
    self.screen_width = 1024
    self.screen_height = 768
    
    # Camera resolution stays 640x640 for consistency
```

## 🚀 Extension Ideas

### New Game Modes
1. **Speed Mode**: Reduce timer to 1 second
2. **Giant Board**: 4x4 or 5x5 grid with more columns
3. **Team Mode**: 2v2 with 4 different colors
4. **Challenge Mode**: AI opponent using computer vision

### Advanced Features
1. **Statistics Tracking**: Win/loss records, average game time
2. **Replay System**: Record and playback games
3. **Network Multiplayer**: Play over internet
4. **Voice Commands**: Audio control integration
5. **Gesture Recognition**: Hand tracking for moves

### Integration Enhancements
1. **Multiple Cameras**: Different angles for better detection
2. **Projection Mapping**: Display game board on physical surface
3. **Haptic Feedback**: Vibration when moves made
4. **Mobile App**: Smartphone as controller

## 📚 API Reference

### Game State Access
```python
# Access current game state
game = interface.game

# Check board position
symbol = game.board[row][col]  # Returns None, 'X', or 'O'

# Get current player
current_player = game.current_player  # Returns 'X' or 'O'

# Check game status
is_over = game.game_over
winner = game.winner  # Returns 'X', 'O', or None
```

### Camera Integration
```python
# Access color recognizer
recognizer = interface.color_recognizer

# Get raw detections
all_detections = recognizer.get_detections()

# Get filtered detections
filtered = recognizer.get_detections(active_colors)

# Manual frame processing
frame = recognizer.get_current_frame()
detections = recognizer.detect_colors_in_frame(frame, active_colors)
```

## 🐛 Common Issues and Solutions

### Detection Problems
```python
# Issue: Objects not detected consistently
# Solution: Improve lighting and object size

# Issue: Wrong color detected
# Solution: Adjust HSV ranges in recognizer.py

# Issue: Timer not working
# Solution: Check if correct player's color is being held

# Issue: Multiple detections interfering
# Solution: Remove background objects of same colors
```

### Performance Issues
```python
# Issue: Low frame rate
# Solution: Close other applications, check CPU usage

# Issue: Memory leaks
# Solution: Ensure proper cleanup in finally blocks

# Issue: Camera lag
# Solution: Verify 640x640 resolution, update drivers
```

## 📄 License and Contributing

### Code Style
- Follow PEP 8 Python style guidelines
- Use type hints for function parameters and returns
- Add docstrings for all public methods
- Keep functions focused and single-purpose

### Contributing Guidelines
1. Test thoroughly with different cameras and lighting
2. Ensure backward compatibility with existing saves
3. Add appropriate error handling and user feedback
4. Update documentation for any API changes

---

**🛠️ Ready to extend the game?** Use this guide to build amazing new features!