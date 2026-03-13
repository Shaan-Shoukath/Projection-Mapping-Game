"""
Animation utilities for smooth UI transitions
"""

import pygame
import math
from typing import Tuple


class Animator:
    """Handles smooth animations for UI elements"""
    
    @staticmethod
    def ease_in_out_cubic(t: float) -> float:
        """Smooth easing function"""
        if t < 0.5:
            return 4 * t * t * t
        else:
            return 1 - pow(-2 * t + 2, 3) / 2
    
    @staticmethod
    def ease_out_bounce(t: float) -> float:
        """Bouncy easing for button presses"""
        n1 = 7.5625
        d1 = 2.75
        
        if t < 1 / d1:
            return n1 * t * t
        elif t < 2 / d1:
            t -= 1.5 / d1
            return n1 * t * t + 0.75
        elif t < 2.5 / d1:
            t -= 2.25 / d1
            return n1 * t * t + 0.9375
        else:
            t -= 2.625 / d1
            return n1 * t * t + 0.984375
    
    @staticmethod
    def pulse(time: float, speed: float = 1.0) -> float:
        """Create pulsing animation"""
        return (math.sin(time * speed) + 1) / 2


class ParticleEffect:
    """Simple particle system for visual effects"""
    
    def __init__(self):
        self.particles = []
        
    def emit(self, x: int, y: int, color: Tuple[int, int, int], count: int = 5):
        """Emit particles at position"""
        for _ in range(count):
            particle = {
                'x': x,
                'y': y,
                'vx': (pygame.math.Vector2(1, 0).rotate(360 * pygame.math.Vector2(0.5, 0.5).length())).x * 100,
                'vy': (pygame.math.Vector2(1, 0).rotate(360 * pygame.math.Vector2(0.5, 0.5).length())).y * 100,
                'color': color,
                'life': 1.0,
                'size': 4
            }
            self.particles.append(particle)
    
    def update(self, dt: float):
        """Update particle system"""
        for particle in self.particles[:]:
            particle['x'] += particle['vx'] * dt
            particle['y'] += particle['vy'] * dt
            particle['life'] -= dt * 2
            particle['size'] = max(1, int(particle['size'] * 0.95))
            
            if particle['life'] <= 0:
                self.particles.remove(particle)
    
    def draw(self, surface: pygame.Surface):
        """Draw particles"""
        for particle in self.particles:
            alpha = int(255 * particle['life'])
            color = (*particle['color'], alpha)
            
            # Create surface for alpha blending
            particle_surf = pygame.Surface((particle['size'] * 2, particle['size'] * 2))
            particle_surf.set_alpha(alpha)
            pygame.draw.circle(particle_surf, particle['color'], 
                             (particle['size'], particle['size']), 
                             particle['size'])
            
            surface.blit(particle_surf, (particle['x'] - particle['size'], 
                                       particle['y'] - particle['size']))


class ScreenTransition:
    """Handle smooth screen transitions"""
    
    def __init__(self, duration: float = 0.5):
        self.duration = duration
        self.progress = 0.0
        self.transitioning = False
        self.direction = "out"  # "in" or "out"
        
    def start_transition(self, direction: str = "out"):
        """Start screen transition"""
        self.direction = direction
        self.progress = 0.0
        self.transitioning = True
        
    def update(self, dt: float) -> bool:
        """Update transition, returns True when complete"""
        if not self.transitioning:
            return False
            
        self.progress += dt / self.duration
        
        if self.progress >= 1.0:
            self.progress = 1.0
            self.transitioning = False
            return True
            
        return False
    
    def draw_overlay(self, surface: pygame.Surface):
        """Draw transition overlay"""
        if not self.transitioning and self.direction == "in":
            return
            
        # Calculate alpha based on direction and progress
        if self.direction == "out":
            alpha = int(255 * Animator.ease_in_out_cubic(self.progress))
        else:  # "in"
            alpha = int(255 * (1 - Animator.ease_in_out_cubic(self.progress)))
            
        # Create overlay
        overlay = pygame.Surface(surface.get_size())
        overlay.fill((0, 0, 0))
        overlay.set_alpha(alpha)
        surface.blit(overlay, (0, 0))