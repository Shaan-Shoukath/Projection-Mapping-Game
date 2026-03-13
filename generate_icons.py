"""
Icon Generator - Creates simple pygame icons for the mapping system
"""
import pygame
import os

def create_icon(text: str, filename: str, size: int = 32, bg_color=(0, 100, 200), text_color=(255, 255, 255)):
    """Create a simple text-based icon"""
    pygame.init()
    surface = pygame.Surface((size, size))
    surface.fill(bg_color)
    
    font = pygame.font.Font(None, size - 8)
    text_surf = font.render(text, True, text_color)
    text_rect = text_surf.get_rect(center=(size//2, size//2))
    surface.blit(text_surf, text_rect)
    
    # Add border
    pygame.draw.rect(surface, text_color, (0, 0, size, size), 2)
    
    return surface

def generate_sample_icons():
    """Generate sample icons for the mapping system"""
    icons_dir = "assets/icons"
    os.makedirs(icons_dir, exist_ok=True)
    
    icons = [
        ("🍕", "food.png", (200, 100, 50)),
        ("📚", "library.png", (50, 150, 200)),
        ("🚻", "restroom.png", (150, 50, 150)),
        ("ℹ️", "info.png", (50, 200, 50)),
        ("🚪", "exit.png", (200, 50, 50)),
        ("☕", "cafe.png", (139, 69, 19)),
        ("🎭", "theater.png", (100, 50, 200)),
        ("🏪", "shop.png", (200, 200, 50))
    ]
    
    for emoji, filename, color in icons:
        icon_surface = create_icon(emoji, filename, 32, color)
        pygame.image.save(icon_surface, os.path.join(icons_dir, filename))
    
    print(f"✅ Generated {len(icons)} sample icons in {icons_dir}")

if __name__ == "__main__":
    generate_sample_icons()
    pygame.quit()