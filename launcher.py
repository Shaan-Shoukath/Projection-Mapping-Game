"""
Modern Modular Pygame Launcher for Projection Mapping Suite
Automatically discovers and loads game modules from games folder
Features beautiful modern UI with animations and effects
"""

import pygame
import sys
import os
import math
import importlib.util
from pathlib import Path
from typing import List, Optional, Tuple

# Import modern UI components
try:
    from ui import Button, Card, GameHUD, ScreenTransition, ParticleEffect, current_theme as theme
except ImportError:
    print("⚠️ UI components not available, using basic interface")
    Button = Card = GameHUD = ScreenTransition = ParticleEffect = theme = None


class GameModule:
    """Represents a discoverable game module"""
    def __init__(self, name: str, description: str, module_path: str, run_function):
        self.name = name
        self.description = description
        self.module_path = module_path
        self.run_function = run_function


class ModularLauncher:
    """
    Modular launcher with automatic game discovery
    Scans games folder for Python modules with game interface
    """
    
    def __init__(self):
        """Initialize the launcher"""
        pygame.init()
        
        # Screen setup
        self.screen_width = 900
        self.screen_height = 700
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Projection Mapping Suite")
        
        # Modern UI setup
        self.use_modern_ui = Button is not None
        if self.use_modern_ui:
            self.theme = theme
            self.transition = ScreenTransition()
            self.particles = ParticleEffect()
            self.buttons = []
            self.main_card = Card(50, 50, self.screen_width - 100, self.screen_height - 100)
        
        # Fallback colors for basic UI
        self.colors = {
            'background': (20, 25, 40),
            'accent': (70, 130, 200), 
            'highlight': (100, 160, 255),
            'text': (220, 220, 220),
            'text_dim': (150, 150, 150),
            'button': (50, 60, 80),
            'button_hover': (70, 80, 100),
            'button_selected': (90, 100, 120)
        }
        
        # Fonts
        self.font_title = pygame.font.Font(None, 72)
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 24)
        
        # UI state
        self.modules = []
        self.selected_module = 0
        self.mouse_pos = (0, 0)
        
        # Module discovery
        self._discover_modules()
        
        # Create modern UI buttons
        if self.use_modern_ui:
            self._create_modern_buttons()
        
        ui_type = "Modern" if self.use_modern_ui else "Basic"
        print(f"🚀 {ui_type} Launcher initialized")
        print(f"   Discovered {len(self.modules)} modules")
    
    def _discover_modules(self):
        """Automatically discover game modules from games folder"""
        self.modules = []
        
        # Look for game folders in games directory
        games_dir = Path("games")
        
        if not games_dir.exists():
            print("⚠️ Games directory not found")
            return
        
        for game_folder in games_dir.iterdir():
            if not game_folder.is_dir():
                continue
                
            # Look for main Python file in game folder (same name as folder)
            main_file = game_folder / f"{game_folder.name}.py"
            
            if not main_file.exists():
                # Also try looking for any .py file in the folder
                py_files = list(game_folder.glob("*.py"))
                if py_files:
                    main_file = py_files[0]  # Use first Python file found
                else:
                    continue
                
            try:
                # Load module dynamically
                spec = importlib.util.spec_from_file_location(game_folder.name, main_file)
                if spec and spec.loader:
                    module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(module)
                    
                    # Check if module has the required interface
                    if hasattr(module, 'module') and hasattr(module.module, 'name'):
                        game_module = GameModule(
                            name=module.module.name,
                            description=getattr(module.module, 'description', 'No description'),
                            module_path=str(main_file),
                            run_function=module.module.run
                        )
                        self.modules.append(game_module)
                        print(f"✅ Discovered module: {game_module.name}")
                    
            except Exception as e:
                print(f"⚠️ Error loading {main_file}: {e}")
        
        # Sort modules by name
        self.modules.sort(key=lambda x: x.name)
    
    def _create_modern_buttons(self):
        """Create modern UI buttons for each module"""
        if not self.use_modern_ui:
            return
            
        self.buttons = []
        button_width = 350
        button_height = 70
        start_y = 200
        spacing = 20
        
        for i, module in enumerate(self.modules):
            button_x = (self.screen_width - button_width) // 2
            button_y = start_y + i * (button_height + spacing)
            
            def create_click_handler(mod):
                return lambda: self._launch_module_modern(mod)
            
            button = Button(
                button_x, button_y, button_width, button_height,
                module.name, self.font_large,
                onClick=create_click_handler(module),
                style="primary" if i == self.selected_module else "secondary"
            )
            self.buttons.append(button)
    
    def _launch_module_modern(self, module: GameModule):
        """Launch module with modern transition"""
        print(f"🎮 Launching: {module.name}")
        
        # Start transition
        if self.use_modern_ui:
            self.transition.start_transition("out")
            self.particles.emit(self.screen_width // 2, self.screen_height // 2, 
                              self.theme.PRIMARY, 10)
        
        try:
            # Hide launcher window temporarily
            pygame.display.iconify()
            
            # Run the selected module
            module.run_function()
            
            # Restore launcher window
            pygame.display.set_mode((self.screen_width, self.screen_height))
            
            # Start fade in transition
            if self.use_modern_ui:
                self.transition.start_transition("in")
            
        except Exception as e:
            print(f"❌ Error running {module.name}: {e}")
            import traceback
            traceback.print_exc()
    
    def run(self):
        """Main launcher loop"""
        clock = pygame.time.Clock()
        running = True
        
        while running:
            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_UP and self.modules:
                        self.selected_module = (self.selected_module - 1) % len(self.modules)
                    elif event.key == pygame.K_DOWN and self.modules:
                        self.selected_module = (self.selected_module + 1) % len(self.modules)
                    elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        self._launch_selected_module()
                    elif event.key == pygame.K_r:
                        self._discover_modules()  # Refresh modules
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:  # Left click
                        if self.use_modern_ui:
                            self._handle_modern_events(event)
                        else:
                            self._handle_mouse_click(event.pos)
                elif event.type == pygame.MOUSEMOTION:
                    self.mouse_pos = event.pos
                    if self.use_modern_ui:
                        self._handle_modern_events(event)
                    else:
                        self._handle_mouse_hover(event.pos)
            
            # Update modern UI
            dt = clock.tick(60) / 1000.0  # Delta time in seconds
            
            if self.use_modern_ui:
                # Update animations
                for button in self.buttons:
                    button.update(dt)
                self.transition.update(dt)
                self.particles.update(dt)
            
            # Render
            try:
                if self.use_modern_ui:
                    self._render_modern()
                else:
                    self._render()
                pygame.display.flip()
            except pygame.error as e:
                print(f"⚠️  Render error: {e}")
                running = False
                break
        
        self._cleanup()
    
    def _handle_modern_events(self, event: pygame.event.Event):
        """Handle events for modern UI"""
        for i, button in enumerate(self.buttons):
            if button.handle_event(event):
                # Button was clicked
                self.selected_module = i
                # Update button styles
                for j, btn in enumerate(self.buttons):
                    btn.style = "primary" if j == i else "secondary"
                    btn.colors = btn._get_style_colors(btn.style)
    
    def _handle_mouse_click(self, pos):
        """Handle mouse click events"""
        # Check if click is on a module button
        button_start_y = 280
        button_height = 80
        button_margin = 20
        
        for i, module in enumerate(self.modules):
            button_y = button_start_y + i * (button_height + button_margin)
            button_rect = pygame.Rect(250, button_y, 400, button_height)
            
            if button_rect.collidepoint(pos):
                self.selected_module = i
                self._launch_selected_module()
                break
    
    def _handle_mouse_hover(self, pos):
        """Handle mouse hover for button highlighting"""
        button_start_y = 280
        button_height = 80
        button_margin = 20
        
        for i, module in enumerate(self.modules):
            button_y = button_start_y + i * (button_height + button_margin)
            button_rect = pygame.Rect(250, button_y, 400, button_height)
            
            if button_rect.collidepoint(pos):
                self.selected_module = i
                break
    
    def _launch_selected_module(self):
        """Launch the currently selected module"""
        if not self.modules or self.selected_module >= len(self.modules):
            return
        
        selected = self.modules[self.selected_module]
        
        print(f"🎮 Launching: {selected.name}")
        
        try:
            # Hide launcher window temporarily
            pygame.display.iconify()
            
            # Run the selected module
            selected.run_function()
            
            # Restore launcher window
            pygame.display.set_mode((self.screen_width, self.screen_height))
            
        except Exception as e:
            print(f"❌ Error running {selected.name}: {e}")
            import traceback
            traceback.print_exc()
    
    def _render(self):
        """Render the launcher interface"""
        try:
            # Check if display is still available
            if pygame.get_init() and self.screen.get_flags() != 0:
                # Clear screen with gradient-like background
                self.screen.fill(self.colors['background'])
            else:
                # Display has been closed, stop rendering
                self.running = False
                return
        except pygame.error as e:
            # Handle pygame display errors gracefully
            print(f"⚠️  Display error: {e}")
            self.running = False
            return
        
        # Draw subtle background pattern
        for y in range(0, self.screen_height, 40):
            for x in range(0, self.screen_width, 40):
                if (x // 40 + y // 40) % 2 == 0:
                    rect = pygame.Rect(x, y, 40, 40)
                    pygame.draw.rect(self.screen, (25, 30, 45), rect)
        
        # Draw title
        title_text = "Projection Mapping Suite"
        title_surface = self.font_title.render(title_text, True, self.colors['highlight'])
        title_rect = title_surface.get_rect(center=(self.screen_width // 2, 100))
        self.screen.blit(title_surface, title_rect)
        
        # Draw subtitle
        subtitle_text = "Select a module to launch"
        subtitle_surface = self.font_medium.render(subtitle_text, True, self.colors['text_dim'])
        subtitle_rect = subtitle_surface.get_rect(center=(self.screen_width // 2, 150))
        self.screen.blit(subtitle_surface, subtitle_rect)
        
        # Draw module buttons
        if self.modules:
            self._draw_module_buttons()
        else:
            # No modules found message
            no_modules_text = "No game modules found in games folder"
            no_modules_surface = self.font_large.render(no_modules_text, True, self.colors['text_dim'])
            no_modules_rect = no_modules_surface.get_rect(center=(self.screen_width // 2, 350))
            self.screen.blit(no_modules_surface, no_modules_rect)
            
            instruction_text = "Press R to refresh"
            instruction_surface = self.font_medium.render(instruction_text, True, self.colors['text_dim'])
            instruction_rect = instruction_surface.get_rect(center=(self.screen_width // 2, 400))
            self.screen.blit(instruction_surface, instruction_rect)
        
        # Draw instructions
        self._draw_instructions()
    
    def _render_modern(self):
        """Render with modern UI components"""
        # Clear screen with modern background
        self.screen.fill(self.theme.BACKGROUND)
        
        # Draw animated background pattern
        self._draw_modern_background()
        
        # Draw main card container
        def draw_card_content(surface, rect):
            # Title
            title_text = "Projection Mapping Suite"
            title_surface = self.font_title.render(title_text, True, self.theme.TEXT_PRIMARY)
            title_rect = title_surface.get_rect(center=(rect.centerx, rect.y + 80))
            surface.blit(title_surface, title_rect)
            
            # Subtitle with animated glow
            subtitle_text = "Select a module to launch"
            subtitle_surface = self.font_medium.render(subtitle_text, True, self.theme.TEXT_SECONDARY)
            subtitle_rect = subtitle_surface.get_rect(center=(rect.centerx, rect.y + 140))
            surface.blit(subtitle_surface, subtitle_rect)
        
        self.main_card.draw(self.screen, draw_card_content)
        
        # Draw modern buttons
        if self.modules:
            for button in self.buttons:
                button.draw(self.screen)
        else:
            # No modules message with modern styling
            self._draw_no_modules_modern()
        
        # Draw particle effects
        self.particles.draw(self.screen)
        
        # Draw transition overlay
        self.transition.draw_overlay(self.screen)
    
    def _draw_modern_background(self):
        """Draw animated background pattern"""
        import time
        current_time = time.time()
        
        # Animated grid pattern
        grid_size = 60
        for x in range(0, self.screen_width, grid_size):
            for y in range(0, self.screen_height, grid_size):
                # Calculate animated alpha
                distance = ((x - self.screen_width//2)**2 + (y - self.screen_height//2)**2)**0.5
                wave = math.sin(current_time * 2 + distance * 0.01) * 0.5 + 0.5
                alpha = int(20 * wave)
                
                if alpha > 5:
                    color = (*self.theme.SURFACE, alpha)
                    dot_surface = pygame.Surface((4, 4))
                    dot_surface.set_alpha(alpha)
                    dot_surface.fill(self.theme.SURFACE)
                    self.screen.blit(dot_surface, (x, y))
    
    def _draw_no_modules_modern(self):
        """Draw no modules message with modern styling"""
        card = Card(
            (self.screen_width - 400) // 2,
            (self.screen_height - 150) // 2,
            400, 150
        )
        
        def draw_content(surface, rect):
            # Icon (using text for now)
            icon_text = "📁"
            icon_surface = self.font_title.render(icon_text, True, self.theme.TEXT_TERTIARY)
            icon_rect = icon_surface.get_rect(center=(rect.centerx, rect.y + 50))
            surface.blit(icon_surface, icon_rect)
            
            # Message
            message = "No game modules found"
            message_surface = self.font_medium.render(message, True, self.theme.TEXT_SECONDARY)
            message_rect = message_surface.get_rect(center=(rect.centerx, rect.y + 100))
            surface.blit(message_surface, message_rect)
            
            # Instruction
            instruction = "Press R to refresh"
            instruction_surface = self.font_small.render(instruction, True, self.theme.TEXT_TERTIARY)
            instruction_rect = instruction_surface.get_rect(center=(rect.centerx, rect.y + 125))
            surface.blit(instruction_surface, instruction_rect)
        
        card.draw(self.screen, draw_content)
    
    def _draw_module_buttons(self):
        """Draw the module selection buttons"""
        button_width = 400
        button_height = 80
        button_start_y = 280
        button_margin = 20
        
        for i, module in enumerate(self.modules):
            button_y = button_start_y + i * (button_height + button_margin)
            button_x = (self.screen_width - button_width) // 2
            
            button_rect = pygame.Rect(button_x, button_y, button_width, button_height)
            
            # Determine button color
            if i == self.selected_module:
                color = self.colors['button_selected']
                border_color = self.colors['highlight']
                border_width = 3
            else:
                color = self.colors['button']
                border_color = self.colors['accent']
                border_width = 2
            
            # Draw button background
            pygame.draw.rect(self.screen, color, button_rect)
            pygame.draw.rect(self.screen, border_color, button_rect, border_width)
            
            # Draw module name
            name_surface = self.font_large.render(module.name, True, self.colors['text'])
            name_rect = name_surface.get_rect()
            name_rect.centerx = button_rect.centerx
            name_rect.y = button_rect.y + 15
            self.screen.blit(name_surface, name_rect)
            
            # Draw module description
            desc_surface = self.font_small.render(module.description, True, self.colors['text_dim'])
            desc_rect = desc_surface.get_rect()
            desc_rect.centerx = button_rect.centerx
            desc_rect.y = button_rect.y + 50
            self.screen.blit(desc_surface, desc_rect)
    
    def _draw_instructions(self):
        """Draw control instructions"""
        instructions = [
            "Controls:",
            "↑↓ - Navigate modules",
            "Enter/Space - Launch module",
            "R - Refresh module list",
            "ESC - Exit launcher"
        ]
        
        start_y = self.screen_height - 120
        for i, instruction in enumerate(instructions):
            color = self.colors['text'] if i == 0 else self.colors['text_dim']
            font = self.font_medium if i == 0 else self.font_small
            
            instruction_surface = font.render(instruction, True, color)
            instruction_rect = instruction_surface.get_rect()
            instruction_rect.x = 50
            instruction_rect.y = start_y + i * 20
            self.screen.blit(instruction_surface, instruction_rect)
    
    def _cleanup(self):
        """Cleanup resources"""
        pygame.quit()
        print("🧹 Launcher cleanup complete")


def main():
    """Main entry point"""
    try:
        launcher = ModularLauncher()
        launcher.run()
    except pygame.error as e:
        if "display Surface quit" in str(e):
            print("🪟 Display closed - launcher stopping gracefully")
        else:
            print(f"❌ Pygame error: {e}")
    except KeyboardInterrupt:
        print("\n⏹️  Interrupted by user")
    except Exception as e:
        print(f"❌ Launcher error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Ensure pygame is properly closed
        try:
            pygame.quit()
        except:
            pass
        print("✅ Launcher shutdown complete")


if __name__ == "__main__":
    main()