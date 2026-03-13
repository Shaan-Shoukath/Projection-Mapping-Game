"""
Modern Color Themes for UI Components
"""

import pygame
from typing import Dict, Tuple

class Theme:
    """Base theme class"""
    
    # Modern color palette
    PRIMARY = (64, 123, 255)      # Modern blue
    SECONDARY = (108, 99, 255)    # Purple accent
    SUCCESS = (52, 199, 89)       # Green
    WARNING = (255, 149, 0)       # Orange  
    DANGER = (255, 59, 48)        # Red
    
    # Neutral colors
    BACKGROUND = (28, 28, 30)     # Dark background
    SURFACE = (44, 44, 46)        # Card background
    SURFACE_HOVER = (58, 58, 60)  # Hover state
    
    # Text colors
    TEXT_PRIMARY = (255, 255, 255)    # White text
    TEXT_SECONDARY = (174, 174, 178)  # Gray text
    TEXT_TERTIARY = (99, 99, 102)    # Dim text
    
    # Accent colors for games
    GAME_RED = (255, 69, 58)
    GAME_GREEN = (48, 209, 88)
    GAME_BLUE = (64, 200, 224)
    GAME_YELLOW = (255, 214, 10)
    GAME_ORANGE = (255, 159, 10)


class LightTheme(Theme):
    """Light theme variant"""
    BACKGROUND = (242, 242, 247)
    SURFACE = (255, 255, 255)
    SURFACE_HOVER = (229, 229, 234)
    TEXT_PRIMARY = (28, 28, 30)
    TEXT_SECONDARY = (99, 99, 102)
    TEXT_TERTIARY = (174, 174, 178)


# Export current theme
current_theme = Theme()