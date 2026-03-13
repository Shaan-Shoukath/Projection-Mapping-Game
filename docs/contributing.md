# Contributing Guide

## 🤝 Welcome Contributors!

Thank you for your interest in contributing to the Projection Mapping App Suite! This guide will help you understand how to extend the platform with new modules and features.

## 🏗️ Architecture Overview

### Modular Design
The launcher uses a dynamic module discovery system that automatically detects and loads new game modules. Each module is a self-contained Python file that implements a specific interface.

### Core Components
- **`launcher.py`**: Main application with module discovery and UI
- **Game Modules**: Individual `.py` files implementing the module interface
- **Documentation**: Comprehensive guides in the `docs/` folder
- **Configuration**: Simple `requirements.txt` for dependencies

### Module Interface
All modules must implement this basic structure:
```python
class YourModule:
    def __init__(self):
        self.name = "Your Module Name"
        self.description = "Brief description"
    
    def run(self):
        # Main module logic here
        pass
```

## 📋 Development Prerequisites

### Required Software
- **Python 3.8+**: Core language (tested with 3.13.7)
- **Git**: Version control for contributions
- **Text Editor**: VS Code recommended with Python extension

### Python Dependencies
Install the core dependencies:
```bash
pip install pygame>=2.5.0 numpy>=1.24.0 opencv-python>=4.8.1
```

### Development Setup
1. **Clone Repository**:
   ```bash
   git clone <repository-url>
   cd PM-GAME
   ```

2. **Create Virtual Environment**:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # macOS/Linux
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Test Installation**:
   ```bash
   python launcher.py
   ```

## 🎮 Creating New Modules

### Module Template
Create a new file (e.g., `your_module.py`) with this template:

```python
import pygame
import sys

class YourModule:
    """
    Template for new projection mapping modules.
    Replace 'Your Module' with descriptive name.
    """
    
    def __init__(self):
        # Module metadata (required)
        self.name = "Your Module"
        self.description = "Brief description of functionality"
        
        # Pygame setup (if using graphics)
        self.screen = None
        self.clock = None
        self.running = False
        
    def run(self):
        """
        Main entry point called by launcher.
        Implement your module logic here.
        """
        try:
            self._initialize()
            self._main_loop()
        except Exception as e:
            print(f"Error in {self.name}: {e}")
        finally:
            self._cleanup()
    
    def _initialize(self):
        """Setup module (pygame, OpenCV, etc.)"""
        pygame.init()
        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption(self.name)
        self.clock = pygame.time.Clock()
        self.running = True
        
    def _main_loop(self):
        """Main game/application loop"""
        while self.running:
            self._handle_events()
            self._update()
            self._draw()
            self.clock.tick(60)  # 60 FPS
    
    def _handle_events(self):
        """Process user input and pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                # Add your custom key handling here
    
    def _update(self):
        """Update game state, physics, AI, etc."""
        pass  # Implement your update logic
    
    def _draw(self):
        """Render graphics to screen"""
        self.screen.fill((0, 0, 0))  # Clear screen
        
        # Draw your content here
        
        pygame.display.flip()  # Update display
    
    def _cleanup(self):
        """Clean up resources"""
        if pygame.get_init():
            pygame.quit()

# Create module instance for launcher discovery
module = YourModule()
```

### OpenCV Integration Example
For modules using camera input:

```python
import cv2
import threading
import numpy as np

class CameraModule:
    def __init__(self):
        self.name = "Camera Module"
        self.description = "Uses webcam input"
        
        # Camera setup
        self.cap = None
        self.frame = None
        self.camera_thread = None
        self.camera_running = False
    
    def _initialize(self):
        """Setup with camera"""
        pygame.init()
        self.screen = pygame.display.set_mode((1200, 600))  # Wider for camera
        pygame.display.set_caption(self.name)
        self.clock = pygame.time.Clock()
        
        # Initialize camera
        self.cap = cv2.VideoCapture(0)
        if self.cap.isOpened():
            self._start_camera_thread()
        
        self.running = True
    
    def _start_camera_thread(self):
        """Start camera in separate thread"""
        self.camera_running = True
        self.camera_thread = threading.Thread(target=self._camera_loop)
        self.camera_thread.daemon = True
        self.camera_thread.start()
    
    def _camera_loop(self):
        """Camera capture loop (runs in separate thread)"""
        while self.camera_running:
            ret, frame = self.cap.read()
            if ret:
                self.frame = cv2.flip(frame, 1)  # Mirror horizontally
    
    def _draw(self):
        """Render with camera feed"""
        self.screen.fill((0, 0, 0))
        
        # Draw camera feed if available
        if self.frame is not None:
            # Convert OpenCV frame to pygame surface
            frame_rgb = cv2.cvtColor(self.frame, cv2.COLOR_BGR2RGB)
            frame_rotated = np.rot90(frame_rgb)
            surf = pygame.surfarray.make_surface(frame_rotated)
            surf = pygame.transform.scale(surf, (400, 300))
            self.screen.blit(surf, (800, 0))  # Right side
        
        # Draw your game content on left side (0, 0, 800, 600)
        
        pygame.display.flip()
    
    def _cleanup(self):
        """Clean up camera and pygame"""
        self.camera_running = False
        if self.camera_thread:
            self.camera_thread.join(timeout=1.0)
        if self.cap:
            self.cap.release()
        pygame.quit()
```

### Dual Window Example
For modules needing separate game and camera windows:

```python
class DualWindowModule:
    def __init__(self):
        self.name = "Dual Window Module"
        self.description = "Separate game and camera windows"
        
        self.game_screen = None
        self.camera_screen = None
    
    def _initialize(self):
        """Setup dual windows"""
        pygame.init()
        
        # Main game window
        self.game_screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption(f"{self.name} - Game")
        
        # Camera window (positioned to the right)
        import os
        os.environ['SDL_VIDEO_WINDOW_POS'] = '850,100'
        
        # Create second display (requires manual positioning)
        # Note: pygame doesn't directly support multiple windows
        # Consider using separate processes or single window layout
```

### Module Registration
The launcher automatically discovers modules by:
1. **Scanning Files**: Looks for `.py` files in root directory
2. **Checking Interface**: Verifies module has `name` and `run()` method
3. **Loading Metadata**: Extracts name and description
4. **Adding to Menu**: Creates menu entry automatically

No manual registration required! Just create your `.py` file with the correct interface.

## 🎨 UI Guidelines

### Pygame Best Practices
- **Resolution**: Target 800x600 or 1200x600 (with camera)
- **Frame Rate**: Maintain 60 FPS with `clock.tick(60)`
- **Controls**: Always support ESC key to return to launcher
- **Colors**: Use consistent color schemes across modules
- **Fonts**: Use pygame's default font for consistency

### Camera Integration
- **Threading**: Always use separate thread for camera capture
- **Error Handling**: Gracefully handle camera connection failures
- **Performance**: Limit camera processing to maintain frame rate
- **Cleanup**: Properly release camera resources

### User Experience
- **Clear Instructions**: Display controls and objectives prominently
- **Responsive Input**: Immediate feedback for user actions
- **Error Messages**: Helpful error messages for troubleshooting
- **Accessibility**: Support keyboard navigation where possible

## 🔍 Testing Your Module

### Manual Testing
1. **Launch Test**: Run `python launcher.py` and select your module
2. **Functionality Test**: Verify all features work as expected
3. **Error Handling**: Test with invalid inputs and edge cases
4. **Performance Test**: Check frame rate and responsiveness
5. **Exit Test**: Ensure ESC returns to launcher cleanly

### Integration Testing
```python
# Test launcher discovery
def test_module_discovery():
    from launcher import ModularLauncher
    launcher = ModularLauncher()
    modules = launcher._discover_modules()
    
    # Check if your module is discovered
    module_names = [m.name for m in modules]
    assert "Your Module" in module_names
    print("✓ Module discovered successfully")

# Test module interface
def test_module_interface():
    from your_module import module
    
    # Check required attributes
    assert hasattr(module, 'name')
    assert hasattr(module, 'run')
    assert callable(getattr(module, 'run'))
    print("✓ Module interface correct")

if __name__ == "__main__":
    test_module_discovery()
    test_module_interface()
```

### Performance Benchmarks
- **Startup Time**: <2 seconds to initialize
- **Frame Rate**: Consistent 60 FPS
- **Memory Usage**: <100MB for typical modules
- **CPU Usage**: <50% on modern systems

## 📚 Documentation Standards

### Code Documentation
```python
class YourModule:
    """
    Brief description of module purpose.
    
    This module implements [specific functionality] using [technologies].
    Users can [main interactions] to [achieve goals].
    
    Attributes:
        name (str): Display name for launcher
        description (str): Brief functionality description
    """
    
    def __init__(self):
        """Initialize module with default settings."""
        pass
    
    def run(self):
        """
        Main entry point for module execution.
        
        Sets up pygame/OpenCV, runs main loop, and handles cleanup.
        Exits cleanly on ESC key or window close.
        
        Raises:
            Exception: If initialization fails or critical error occurs
        """
        pass
```

### Module Documentation
Create `docs/your_module.md` following this structure:
```markdown
# Your Module Documentation

## Overview
Brief description and purpose

## Features
- Feature 1: Description
- Feature 2: Description

## Usage Guide
Step-by-step instructions

## Technical Details
Implementation specifics

## Configuration
Customization options

## Troubleshooting
Common issues and solutions
```

## 🚀 Submission Process

### Code Quality Checklist
- [ ] Follows module interface specification
- [ ] Includes proper error handling
- [ ] Supports ESC key to return to launcher
- [ ] Maintains consistent frame rate
- [ ] Properly releases resources on exit
- [ ] Includes docstrings and comments
- [ ] No hardcoded file paths or system-specific code

### Documentation Checklist
- [ ] Module documentation created in `docs/`
- [ ] Code includes comprehensive docstrings
- [ ] README.md updated if adding new dependencies
- [ ] Usage instructions are clear and complete
- [ ] Technical implementation details documented

### Testing Checklist
- [ ] Module launches successfully from launcher
- [ ] All advertised features work correctly
- [ ] Edge cases and errors handled gracefully
- [ ] Performance meets benchmarks
- [ ] Compatible with existing modules

### Submission Steps
1. **Fork Repository**: Create your own fork for development
2. **Create Branch**: Use descriptive branch name (`feature/your-module-name`)
3. **Develop Module**: Implement following guidelines above
4. **Test Thoroughly**: Complete all testing checklists
5. **Create Documentation**: Write comprehensive module docs
6. **Submit Pull Request**: Include description of functionality and testing performed

## 🔧 Advanced Topics

### Custom Dependencies
If your module requires additional packages:

1. **Update requirements.txt**:
   ```
   pygame>=2.5.0
   numpy>=1.24.0
   opencv-python>=4.8.1
   your-package>=1.0.0
   ```

2. **Add conditional imports**:
   ```python
   try:
       import your_package
   except ImportError:
       print("Error: 'your-package' required. Install with: pip install your-package")
       sys.exit(1)
   ```

3. **Document in module docs**: Explain installation requirements

### Multi-Threading
For complex modules using threads:

```python
import threading
import queue

class ThreadedModule:
    def __init__(self):
        self.name = "Threaded Module"
        self.message_queue = queue.Queue()
        self.worker_thread = None
    
    def _start_worker_thread(self):
        """Start background processing thread"""
        self.worker_running = True
        self.worker_thread = threading.Thread(target=self._worker_loop)
        self.worker_thread.daemon = True
        self.worker_thread.start()
    
    def _worker_loop(self):
        """Background processing (AI, networking, etc.)"""
        while self.worker_running:
            # Do background work
            result = self._process_data()
            self.message_queue.put(result)
            threading.Event().wait(0.1)  # Small delay
    
    def _update(self):
        """Process messages from worker thread"""
        try:
            while not self.message_queue.empty():
                message = self.message_queue.get_nowait()
                self._handle_worker_message(message)
        except queue.Empty:
            pass
```

### Configuration Files
For modules with complex settings:

```python
import json
import os

class ConfigurableModule:
    def __init__(self):
        self.name = "Configurable Module"
        self.config = self._load_config()
    
    def _load_config(self):
        """Load module configuration from JSON file"""
        config_path = "config/your_module.json"
        default_config = {
            "setting1": "default_value",
            "setting2": 42,
            "colors": {"primary": [255, 0, 0]}
        }
        
        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                user_config = json.load(f)
                # Merge with defaults
                default_config.update(user_config)
        
        return default_config
    
    def _save_config(self):
        """Save current configuration"""
        os.makedirs("config", exist_ok=True)
        with open("config/your_module.json", 'w') as f:
            json.dump(self.config, f, indent=2)
```

### Asset Management
For modules using images, sounds, or other assets:

```python
import os
from pathlib import Path

class AssetModule:
    def __init__(self):
        self.name = "Asset Module"
        self.assets_dir = Path("assets/your_module")
        self.images = {}
        self.sounds = {}
    
    def _load_assets(self):
        """Load all required assets"""
        # Create asset directory if it doesn't exist
        self.assets_dir.mkdir(parents=True, exist_ok=True)
        
        # Load images
        image_dir = self.assets_dir / "images"
        if image_dir.exists():
            for img_file in image_dir.glob("*.png"):
                name = img_file.stem
                self.images[name] = pygame.image.load(img_file)
        
        # Load sounds (if using pygame.mixer)
        sound_dir = self.assets_dir / "sounds"
        if sound_dir.exists():
            for sound_file in sound_dir.glob("*.wav"):
                name = sound_file.stem
                self.sounds[name] = pygame.mixer.Sound(sound_file)
```

## 🤔 Getting Help

### Common Questions

**Q: My module isn't appearing in the launcher**
A: Check that your `.py` file has a `module` variable with `name` attribute and `run()` method.

**Q: How do I handle camera errors gracefully?**
A: Always check `cap.isOpened()` and provide fallback functionality if camera unavailable.

**Q: Can I use external libraries?**
A: Yes, but update `requirements.txt` and document installation requirements.

**Q: How do I test without the full launcher?**
A: Add a `if __name__ == "__main__": module.run()` block for standalone testing.

### Support Channels
- **GitHub Issues**: Bug reports and feature requests
- **Documentation**: Comprehensive guides in `docs/` folder
- **Code Examples**: Study existing modules for patterns
- **Community**: Connect with other contributors

### Best Practices Summary
1. **Start Simple**: Begin with basic template, add complexity gradually
2. **Test Early**: Test integration with launcher from the beginning
3. **Document Everything**: Code comments, docstrings, and module docs
4. **Handle Errors**: Graceful degradation when things go wrong
5. **Follow Conventions**: Consistent naming, structure, and patterns
6. **Think Modular**: Keep modules independent and self-contained

---

**Ready to contribute? Start with the module template and bring your ideas to life!**

*For technical questions about specific modules, see their individual documentation in the `docs/` folder.*