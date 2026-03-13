"""
Column-Based Tic-Tac-Toe with Color Detection

A clean, optimized tic-tac-toe game using color detection for column-based input.
Players select 2 colors and hold them in columns for 2 seconds to place symbols.
"""

import sys
import os
import pygame
import cv2
import time
from typing import List, Dict, Set, Optional

# Add the main project directory to path for imports
current_dir = os.path.dirname(__file__)
project_root = os.path.dirname(os.path.dirname(current_dir))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

try:
    from color_detection.recognizer import ColorRecognizer, Color, Detection
except ImportError as e:
    print(f"❌ Import error: {e}")
    print(f"Current directory: {current_dir}")
    print(f"Project root: {project_root}")
    print(f"Python path: {sys.path}")
    raise


class TicTacToeGame:
    """Core game logic for column-based tic-tac-toe"""
    
    def __init__(self, player_colors: List[Color]):
        self.board = [[None for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.player_colors = {'X': player_colors[0], 'O': player_colors[1]}
        self.winner = None
        self.game_over = False
    
    def get_grid_position_from_coordinates(self, x: int, y: int, width: int, height: int) -> tuple:
        """Convert x,y coordinates to grid position (row, col)"""
        # Ensure coordinates are within bounds
        x = max(0, min(x, width - 1))
        y = max(0, min(y, height - 1))
        
        # Calculate grid position using float division for better accuracy
        # Then convert to int to avoid floating point issues
        col = int(min(2, (x * 3.0) / width))
        row = int(min(2, (y * 3.0) / height))
        
        return (row, col)
    
    def make_move(self, row: int, col: int) -> bool:
        """Place symbol at specific grid position"""
        if self.game_over or not (0 <= row <= 2 and 0 <= col <= 2):
            return False
        
        # Check if position is empty
        if self.board[row][col] is None:
            self.board[row][col] = self.current_player
            print(f"🎯 {self.current_player} placed at position ({row}, {col})")
            
            if self.check_winner():
                self.winner = self.current_player
                self.game_over = True
                print(f"🏆 {self.winner} wins!")
            elif self.is_board_full():
                self.game_over = True
                print("🤝 It's a tie!")
            else:
                self.current_player = 'O' if self.current_player == 'X' else 'X'
            return True
        else:
            print(f"⚠️ Position ({row}, {col}) is already occupied by {self.board[row][col]}!")
            return False
    
    def check_winner(self) -> bool:
        """Check for winning condition"""
        # Check rows
        for row in self.board:
            if row[0] == row[1] == row[2] and row[0] is not None:
                return True
        
        # Check columns
        for col in range(3):
            if (self.board[0][col] == self.board[1][col] == self.board[2][col] 
                and self.board[0][col] is not None):
                return True
        
        # Check diagonals
        if (self.board[0][0] == self.board[1][1] == self.board[2][2] 
            and self.board[0][0] is not None):
            return True
        if (self.board[0][2] == self.board[1][1] == self.board[2][0] 
            and self.board[0][2] is not None):
            return True
        
        return False
    
    def is_board_full(self) -> bool:
        """Check if board is completely filled"""
        return all(cell is not None for row in self.board for cell in row)
    
    def reset(self):
        """Reset game to initial state"""
        self.board = [[None for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.winner = None
        self.game_over = False


class TicTacToeInterface:
    """Game interface with color selection and camera detection"""
    
    def __init__(self):
        pygame.init()
        
        # Display settings
        self.screen_width = 800
        self.screen_height = 600
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Column Tic-Tac-Toe")
        
        # Colors
        self.BLACK = (0, 0, 0)
        self.WHITE = (255, 255, 255)
        self.BLUE = (70, 130, 200)
        self.GREEN = (100, 200, 100)
        self.RED = (200, 100, 100)
        self.GRAY = (128, 128, 128)
        
        # Game state
        self.state = "color_selection"  # "color_selection" or "game"
        self.selected_colors: Set[Color] = set()
        self.game: Optional[TicTacToeGame] = None
        
        # Color detection
        self.color_recognizer = ColorRecognizer()
        self.camera_width = 640
        self.camera_height = 640
        
        # Timer for automatic placement
        self.detection_timer: Dict[tuple, float] = {}  # Now uses (row, col) tuples
        self.placement_delay = 2.0
        
        # UI elements
        self.restart_button_rect = None
        
        # Fonts
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 24)
    
    def run_color_selection(self) -> bool:
        """Color selection phase"""
        clock = pygame.time.Clock()
        
        while self.state == "color_selection":
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return False
                    elif event.key == pygame.K_RETURN and len(self.selected_colors) == 2:
                        self.state = "game"
                        return True
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self.handle_color_click(event.pos)
            
            self.draw_color_selection()
            pygame.display.flip()
            clock.tick(60)
        
        return True
    
    def handle_color_click(self, pos):
        """Handle color selection clicks"""
        colors = list(Color)
        button_width = 120
        start_x = (self.screen_width - (len(colors) * button_width + (len(colors)-1) * 20)) // 2
        
        for i, color in enumerate(colors):
            button_x = start_x + i * 140
            button_y = 300
            
            if (button_x <= pos[0] <= button_x + button_width and 
                button_y <= pos[1] <= button_y + 80):
                
                if color in self.selected_colors:
                    self.selected_colors.remove(color)
                elif len(self.selected_colors) < 2:
                    self.selected_colors.add(color)
    
    def draw_color_selection(self):
        """Draw color selection interface"""
        self.screen.fill(self.BLACK)
        
        # Title
        title = self.font_large.render("Select 2 Colors for Players", True, self.WHITE)
        self.screen.blit(title, (self.screen_width//2 - title.get_width()//2, 100))
        
        # Instructions
        inst1 = self.font_medium.render("Player X: First selected color", True, self.WHITE)
        inst2 = self.font_medium.render("Player O: Second selected color", True, self.WHITE)
        self.screen.blit(inst1, (self.screen_width//2 - inst1.get_width()//2, 180))
        self.screen.blit(inst2, (self.screen_width//2 - inst2.get_width()//2, 210))
        
        # Color buttons
        colors = list(Color)
        color_map = {
            Color.RED: (255, 0, 0),
            Color.BLUE: (0, 0, 255), 
            Color.GREEN: (0, 255, 0),
            Color.YELLOW: (255, 255, 0),
            Color.ORANGE: (255, 165, 0)
        }
        
        button_width = 120
        start_x = (self.screen_width - (len(colors) * button_width + (len(colors)-1) * 20)) // 2
        
        for i, color in enumerate(colors):
            x = start_x + i * 140
            y = 300
            
            # Button color
            btn_color = color_map.get(color, self.GRAY)
            if color in self.selected_colors:
                pygame.draw.rect(self.screen, btn_color, (x, y, button_width, 80), 5)
            else:
                pygame.draw.rect(self.screen, btn_color, (x, y, button_width, 80))
            
            # Color name
            text = self.font_small.render(color.value.title(), True, self.BLACK if color != Color.BLUE else self.WHITE)
            text_rect = text.get_rect(center=(x + button_width//2, y + 40))
            self.screen.blit(text, text_rect)
        
        # Status
        status = f"Selected: {len(self.selected_colors)}/2 colors"
        status_text = self.font_medium.render(status, True, self.WHITE)
        self.screen.blit(status_text, (self.screen_width//2 - status_text.get_width()//2, 450))
        
        if len(self.selected_colors) == 2:
            ready_text = self.font_medium.render("Press ENTER to start game", True, self.GREEN)
            self.screen.blit(ready_text, (self.screen_width//2 - ready_text.get_width()//2, 500))
    
    def run_game(self):
        """Main game loop"""
        if not self.color_recognizer.initialize():
            print("❌ Failed to initialize camera")
            return False
        
        # Get actual camera dimensions
        self.camera_width, self.camera_height = self.color_recognizer.get_camera_dimensions()
        
        # Create game with selected colors
        color_list = list(self.selected_colors)
        self.game = TicTacToeGame(color_list)
        
        # Setup active colors for detection
        active_colors = {color: (color in self.selected_colors) for color in Color}
        
        print("🎮 Game started!")
        print(f"Player X: {color_list[0].value}")
        print(f"Player O: {color_list[1].value}")
        
        clock = pygame.time.Clock()
        
        try:
            while self.state == "game":
                # Handle events
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return False
                    elif event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            return False
                        elif event.key == pygame.K_r:
                            self.game.reset()
                            self.detection_timer.clear()
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        if event.button == 1:  # Left click
                            if (self.restart_button_rect and 
                                self.restart_button_rect.collidepoint(event.pos)):
                                # Restart button clicked
                                self.game.reset()
                                self.detection_timer.clear()
                                print("🔄 Game restarted via button click")
                
                # Get color detections
                detections = self.color_recognizer.get_detections(active_colors)
                
                # Process for gameplay
                if not self.game.game_over:
                    self.process_detections(detections)
                
                # Display camera feed
                self.display_camera_feed(detections)
                
                # Display game board
                self.draw_game_board()
                
                pygame.display.flip()
                clock.tick(30)
        
        finally:
            self.color_recognizer.cleanup()
        
        return True
    
    def process_detections(self, detections: List[Detection]):
        """Process color detections for gameplay"""
        current_time = time.time()
        current_color = self.game.player_colors[self.game.current_player]
        
        # Find detections for current player
        player_detections = [d for d in detections if d.color == current_color]
        
        if player_detections:
            # Use largest detection
            detection = max(player_detections, key=lambda d: d.area)
            
            # Convert to grid position
            row, col = self.game.get_grid_position_from_coordinates(
                detection.x, detection.y, self.camera_width, self.camera_height)
            
            grid_pos = (row, col)
            
            # Start/update timer for this position
            if grid_pos not in self.detection_timer:
                self.detection_timer[grid_pos] = current_time
                print(f"🎯 {current_color.value} detected at ({detection.x},{detection.y}) -> grid ({row}, {col}) [Camera: {self.camera_width}x{self.camera_height}]")
            
            # Check if ready to place
            if current_time - self.detection_timer[grid_pos] >= self.placement_delay:
                if self.game.make_move(row, col):
                    self.detection_timer.clear()
        else:
            # Clear timers if no valid detection
            self.detection_timer.clear()
    
    def display_camera_feed(self, detections: List[Detection]):
        """Display camera feed with overlays"""
        frame = self.color_recognizer.get_current_frame()
        if frame is None:
            return
        
        # Add grid overlay
        display_frame = self.color_recognizer.draw_tic_tac_toe_grid(frame.copy())
        
        # Add detection markers
        display_frame = self.color_recognizer.draw_detections_on_frame(display_frame, detections)
        
        # Add timer display
        for i, (grid_pos, start_time) in enumerate(self.detection_timer.items()):
            remaining = self.placement_delay - (time.time() - start_time)
            if remaining > 0:
                row, col = grid_pos
                timer_text = f"({row},{col}): {remaining:.1f}s"
                cv2.putText(display_frame, timer_text, (10, 30 + i * 25), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Add current player indicator
        current_color = self.game.player_colors[self.game.current_player]
        player_text = f"Current: {self.game.current_player} ({current_color.value})"
        cv2.putText(display_frame, player_text, (10, display_frame.shape[0] - 20), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        cv2.imshow("Tic-Tac-Toe Camera", display_frame)
        cv2.waitKey(1)
    
    def draw_game_board(self):
        """Draw the game board on pygame screen"""
        self.screen.fill(self.BLACK)
        
        # Board
        board_size = 300
        board_x = (self.screen_width - board_size) // 2
        board_y = 50
        cell_size = board_size // 3
        
        # Draw grid
        for i in range(4):
            # Vertical lines
            x = board_x + i * cell_size
            pygame.draw.line(self.screen, self.WHITE, (x, board_y), (x, board_y + board_size), 2)
            
            # Horizontal lines
            y = board_y + i * cell_size
            pygame.draw.line(self.screen, self.WHITE, (board_x, y), (board_x + board_size, y), 2)
        
        # Draw symbols
        for row in range(3):
            for col in range(3):
                symbol = self.game.board[row][col]
                if symbol:
                    x = board_x + col * cell_size + cell_size // 2
                    y = board_y + row * cell_size + cell_size // 2
                    
                    text = self.font_large.render(symbol, True, self.WHITE)
                    text_rect = text.get_rect(center=(x, y))
                    self.screen.blit(text, text_rect)
        
        # Game status and restart button
        if self.game.game_over:
            if self.game.winner:
                status = f"{self.game.winner} Wins!"
                color = self.GREEN
            else:
                status = "It's a Tie!"
                color = self.BLUE
            
            # Draw restart button
            button_width = 120
            button_height = 40
            button_x = (self.screen_width - button_width) // 2
            button_y = 430
            
            # Store button rect for click detection
            self.restart_button_rect = pygame.Rect(button_x, button_y, button_width, button_height)
            
            # Draw button background
            pygame.draw.rect(self.screen, self.BLUE, self.restart_button_rect)
            pygame.draw.rect(self.screen, self.WHITE, self.restart_button_rect, 2)
            
            # Draw button text
            restart_text = self.font_medium.render("Play Again", True, self.WHITE)
            restart_rect = restart_text.get_rect(center=self.restart_button_rect.center)
            self.screen.blit(restart_text, restart_rect)
        else:
            current_color = self.game.player_colors[self.game.current_player]
            status = f"Current Player: {self.game.current_player} ({current_color.value})"
            color = self.WHITE
            self.restart_button_rect = None  # No button when game is active
        
        status_text = self.font_medium.render(status, True, color)
        self.screen.blit(status_text, (self.screen_width//2 - status_text.get_width()//2, 400))
        
        # Instructions
        if self.game.game_over:
            instructions = [
                "Click 'Play Again' button or press R to restart",
                "ESC - Exit to main menu"
            ]
            y_start = 480
        else:
            instructions = [
                "Hold your color in a grid square for 2 seconds to place",
                "R - Reset game | ESC - Exit"
            ]
            y_start = 450
        
        for i, instruction in enumerate(instructions):
            text = self.font_small.render(instruction, True, self.GRAY)
            y = y_start + i * 25
            self.screen.blit(text, (self.screen_width//2 - text.get_width()//2, y))
    
    def run(self):
        """Main entry point"""
        try:
            if not self.run_color_selection():
                return
            
            if self.state == "game":
                self.run_game()
        
        except Exception as e:
            print(f"❌ Error: {e}")
        finally:
            pygame.quit()
            cv2.destroyAllWindows()


def main():
    """Main function"""
    interface = TicTacToeInterface()
    interface.run()


# Module interface for launcher
class ModuleInfo:
    name = "Grid Tic-Tac-Toe"
    description = "Color-based grid detection with 2-second placement system"
    
    @staticmethod
    def run():
        main()

module = ModuleInfo()


if __name__ == "__main__":
    main()