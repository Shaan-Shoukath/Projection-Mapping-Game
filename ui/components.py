"""
Modern UI Components with Beautiful Design
"""

import pygame
import math
from typing import Callable, Optional, Tuple, List
from .themes import current_theme as theme


class Button:
    """Modern button with hover effects and animations"""
    
    def __init__(self, x: int, y: int, width: int, height: int, 
                 text: str, font: pygame.font.Font,
                 onClick: Optional[Callable] = None,
                 style: str = "primary"):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.onClick = onClick
        self.style = style
        
        # Animation states
        self.hover = False
        self.pressed = False
        self.hover_progress = 0.0
        self.press_progress = 0.0
        
        # Style colors
        self.colors = self._get_style_colors(style)
        
    def _get_style_colors(self, style: str) -> dict:
        """Get colors for button style"""
        styles = {
            "primary": {
                "normal": theme.PRIMARY,
                "hover": (84, 143, 255),
                "pressed": (44, 103, 235),
                "text": theme.TEXT_PRIMARY
            },
            "secondary": {
                "normal": theme.SURFACE,
                "hover": theme.SURFACE_HOVER,
                "pressed": (38, 38, 40),
                "text": theme.TEXT_PRIMARY
            },
            "success": {
                "normal": theme.SUCCESS,
                "hover": (72, 219, 109),
                "pressed": (32, 179, 69),
                "text": theme.TEXT_PRIMARY
            },
            "danger": {
                "normal": theme.DANGER,
                "hover": (255, 79, 68),
                "pressed": (235, 39, 28),
                "text": theme.TEXT_PRIMARY
            }
        }
        return styles.get(style, styles["primary"])
        
    def update(self, dt: float):
        """Update animations"""
        # Hover animation
        target_hover = 1.0 if self.hover else 0.0
        self.hover_progress += (target_hover - self.hover_progress) * dt * 8
        
        # Press animation  
        target_press = 1.0 if self.pressed else 0.0
        self.press_progress += (target_press - self.press_progress) * dt * 12
        
    def handle_event(self, event: pygame.event.Event) -> bool:
        """Handle mouse events, return True if button was clicked"""
        if event.type == pygame.MOUSEMOTION:
            self.hover = self.rect.collidepoint(event.pos)
            
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.rect.collidepoint(event.pos):
                self.pressed = True
                return False
                
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                was_pressed = self.pressed
                self.pressed = False
                if was_pressed and self.rect.collidepoint(event.pos):
                    if self.onClick:
                        self.onClick()
                    return True
        return False
    
    def draw(self, surface: pygame.Surface):
        """Draw the button with modern styling"""
        # Calculate current color based on state
        base_color = self.colors["normal"]
        if self.pressed:
            current_color = self.colors["pressed"]
        elif self.hover:
            # Interpolate to hover color
            hover_color = self.colors["hover"]
            current_color = self._lerp_color(base_color, hover_color, self.hover_progress)
        else:
            current_color = base_color
            
        # Draw shadow (offset based on press state)
        shadow_offset = int(4 * (1 - self.press_progress * 0.5))
        if shadow_offset > 0:
            shadow_rect = self.rect.copy()
            shadow_rect.y += shadow_offset
            pygame.draw.rect(surface, (0, 0, 0, 50), shadow_rect, border_radius=12)
        
        # Draw button background with rounded corners
        button_rect = self.rect.copy()
        button_rect.y -= int(2 * self.press_progress)  # Press animation
        
        pygame.draw.rect(surface, current_color, button_rect, border_radius=12)
        
        # Draw text
        text_surface = self.font.render(self.text, True, self.colors["text"])
        text_rect = text_surface.get_rect(center=button_rect.center)
        surface.blit(text_surface, text_rect)
    
    def _lerp_color(self, color1: Tuple[int, int, int], 
                   color2: Tuple[int, int, int], t: float) -> Tuple[int, int, int]:
        """Linear interpolation between two colors"""
        return (
            int(color1[0] + (color2[0] - color1[0]) * t),
            int(color1[1] + (color2[1] - color1[1]) * t),
            int(color1[2] + (color2[2] - color1[2]) * t)
        )


class Card:
    """Modern card component with shadow and rounded corners"""
    
    def __init__(self, x: int, y: int, width: int, height: int):
        self.rect = pygame.Rect(x, y, width, height)
        self.shadow_offset = 8
        
    def draw(self, surface: pygame.Surface, content_draw: Optional[Callable] = None):
        """Draw card with shadow and call content drawing function"""
        # Draw shadow
        shadow_rect = self.rect.copy()
        shadow_rect.x += self.shadow_offset
        shadow_rect.y += self.shadow_offset
        
        # Create shadow surface with alpha
        shadow_surface = pygame.Surface((shadow_rect.width, shadow_rect.height))
        shadow_surface.fill((0, 0, 0))
        shadow_surface.set_alpha(30)
        pygame.draw.rect(shadow_surface, (0, 0, 0), 
                        (0, 0, shadow_rect.width, shadow_rect.height), 
                        border_radius=16)
        surface.blit(shadow_surface, shadow_rect.topleft)
        
        # Draw card background
        pygame.draw.rect(surface, theme.SURFACE, self.rect, border_radius=16)
        
        # Draw subtle border
        pygame.draw.rect(surface, theme.SURFACE_HOVER, self.rect, 
                        width=1, border_radius=16)
        
        # Call content drawing function if provided
        if content_draw:
            content_draw(surface, self.rect)


class ProgressBar:
    """Animated progress bar"""
    
    def __init__(self, x: int, y: int, width: int, height: int):
        self.rect = pygame.Rect(x, y, width, height)
        self.progress = 0.0
        self.animated_progress = 0.0
        
    def set_progress(self, progress: float):
        """Set progress (0.0 to 1.0)"""
        self.progress = max(0.0, min(1.0, progress))
        
    def update(self, dt: float):
        """Update animation"""
        self.animated_progress += (self.progress - self.animated_progress) * dt * 5
        
    def draw(self, surface: pygame.Surface):
        """Draw progress bar"""
        # Background
        pygame.draw.rect(surface, theme.SURFACE, self.rect, border_radius=self.rect.height // 2)
        
        # Progress fill
        if self.animated_progress > 0:
            fill_width = int(self.rect.width * self.animated_progress)
            fill_rect = pygame.Rect(self.rect.x, self.rect.y, fill_width, self.rect.height)
            pygame.draw.rect(surface, theme.PRIMARY, fill_rect, border_radius=self.rect.height // 2)


class StatusIndicator:
    """Animated status indicator for game states"""
    
    def __init__(self, x: int, y: int, size: int = 20):
        self.x = x
        self.y = y
        self.size = size
        self.pulse = 0.0
        self.status = "inactive"  # inactive, active, success, error
        
    def set_status(self, status: str):
        """Set status: inactive, active, success, error"""
        self.status = status
        
    def update(self, dt: float):
        """Update animation"""
        self.pulse += dt * 4
        
    def draw(self, surface: pygame.Surface):
        """Draw status indicator"""
        colors = {
            "inactive": theme.TEXT_TERTIARY,
            "active": theme.PRIMARY,
            "success": theme.SUCCESS,
            "error": theme.DANGER
        }
        
        color = colors.get(self.status, theme.TEXT_TERTIARY)
        
        # Pulsing animation for active states
        if self.status in ["active", "success", "error"]:
            pulse_factor = (math.sin(self.pulse) * 0.2 + 1.0)
            size = int(self.size * pulse_factor)
        else:
            size = self.size
            
        pygame.draw.circle(surface, color, (self.x, self.y), size // 2)


class GameHUD:
    """Heads-up display for games"""
    
    def __init__(self, width: int, height: int):
        self.width = width  
        self.height = height
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 24)
        
        # HUD elements
        self.score_card = Card(20, 20, 200, 80)
        self.status_card = Card(width - 220, 20, 200, 80)
        
    def draw_player_info(self, surface: pygame.Surface, 
                        current_player: str, player_colors: dict):
        """Draw current player information"""
        def draw_content(surf, rect):
            # Player indicator
            player_text = f"Player {current_player}"
            text_surf = self.font_medium.render(player_text, True, theme.TEXT_PRIMARY)
            surf.blit(text_surf, (rect.x + 15, rect.y + 15))
            
            # Color indicator
            if current_player in player_colors:
                color_name = player_colors[current_player].value
                color_surf = self.font_small.render(color_name.title(), True, theme.TEXT_SECONDARY)
                surf.blit(color_surf, (rect.x + 15, rect.y + 45))
                
        self.score_card.draw(surface, draw_content)
        
    def draw_game_status(self, surface: pygame.Surface, status: str):
        """Draw game status"""
        def draw_content(surf, rect):
            status_surf = self.font_medium.render(status, True, theme.TEXT_PRIMARY)
            text_rect = status_surf.get_rect(center=(rect.centerx, rect.centery))
            surf.blit(status_surf, text_rect)
            
        self.status_card.draw(surface, draw_content)