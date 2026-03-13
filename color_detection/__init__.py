"""
Color Detection Module for Projection Mapping Suite

This module provides the core color detection functionality used by games
and applications in the projection mapping suite.

Exports:
    ColorRecognizer: Main color detection class
    Color: Enum of supported colors  
    Detection: Detection result data structure
"""

from .recognizer import (
    ColorRecognizer,
    Color, 
    Detection
)

# Module metadata
__version__ = "1.0.0"
__author__ = "Projection Mapping Suite Team"

# Define what gets imported with "from color_detection import *"
__all__ = [
    'ColorRecognizer',
    'Color',
    'Detection'
]