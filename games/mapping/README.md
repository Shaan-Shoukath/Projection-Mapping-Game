# Live Camera Mapping Module - User Guide

## Overview
A simple, intuitive mapping system that overlays interactive waypoints and pathfinding on live camera feed. Perfect for creating indoor navigation maps with easy keyboard shortcuts.

## Quick Start Guide

### 🎮 Basic Controls
- **Number Keys**: Switch between modes
  - **1**: Navigation mode (find routes)
  - **2**: Icon placement mode (add locations)  
  - **3**: Block area mode (create obstacles)

### 📍 Keyboard Shortcuts (Easy to Remember!)
Press these keys to select or navigate to locations:
- **F** = Food Court (Red circle)
- **B** = Books/Library (Blue circle)  
- **R** = Restroom (Green circle)
- **I** = Information (Yellow circle)
- **E** = Exit (Purple circle)
- **O** = Office (Orange circle)
- **P** = Parking (Gray circle)
- **M** = Medical (Pink circle)

### 🔧 Utility Keys
- **R** = Reset all blocked areas
- **C** = Clear all icons
- **ESC** = Exit application

## How to Use

### Step 1: Place Locations (Mode 2)
1. Press **2** to enter icon placement mode
2. Press any letter key (F, B, R, I, E, O, P, M) to select icon type
3. Click anywhere on the screen to place that location
4. Repeat for all your locations

### Step 2: Add Obstacles (Mode 3) 
1. Press **3** to enter block area mode
2. Click on grid cells to mark walls, furniture, or blocked areas
3. Click again to unblock areas

### Step 3: Navigate (Mode 1)
1. Press **1** to enter navigation mode  
2. Press any letter key to find a route to that location
3. Green arrows will show the optimal path from entrance

## Features

### ✅ Complete Implementation
- **Live Camera Feed**: Real-time camera as background
- **Simple Colored Circles**: Easy-to-see location markers
- **Intuitive Keyboard**: One letter per location type
- **Smart Pathfinding**: A* algorithm finds optimal routes
- **Interactive Obstacles**: Click to add/remove blocked areas
- **Custom Icons**: Add your own PNG images (optional)

## Usage

### From Launcher
1. Run `python launcher.py` (in virtual environment)
2. Select "Live Camera Mapping" from the menu
3. The mapping system will initialize with camera feed

### Direct Execution
```bash
cd games/mapping
python mapping.py
```

## Simple Workflow

### 🏗️ Setup Your Map (5 minutes)
1. **Run the program**: `python mapping.py` or launch from main menu
2. **Add locations**: Press 2, then F and click to add Food Court
3. **Add more**: Press B and click for Library, R and click for Restroom, etc.
4. **Mark obstacles**: Press 3 and click on walls, furniture, blocked areas
5. **Test navigation**: Press 1, then F to see route to Food Court

### 🧭 Daily Use (Instant)
- Press **1** for navigation mode
- Press **F** to see route to Food Court  
- Press **B** to see route to Library
- Press **R** to see route to Restroom
- And so on...

## Troubleshooting

### Camera Issues
- If camera shows gray screen: Check camera permissions
- If no camera: System works without camera (black background)
- Multiple cameras: Will use default system camera

### Icons Not Showing
- Icons appear as small colored circles on screen
- If too small: Look for bright colored dots  
- Default colors: Red=Food, Blue=Books, Green=Restroom, Yellow=Info

### No Path Found
- Check if destination icon is placed (press 2, select type, click to place)
- Check if path is blocked (press 3 to remove obstacles)  
- Entrance is fixed at top-left corner (green circle)

## Custom Icons (Optional)

### Using Your Own Images
1. Create folder: `games/mapping/icons/`
2. Add PNG files with these exact names:
   - `food.png` - Will replace red circle
   - `books.png` - Will replace blue circle  
   - `restroom.png` - Will replace green circle
   - `info.png` - Will replace yellow circle
   - `exit.png` - Will replace purple circle
   - `office.png` - Will replace orange circle
   - `parking.png` - Will replace gray circle
   - `medical.png` - Will replace pink circle
3. Restart the program to load your custom icons

### Icon Requirements
- Format: PNG files only
- Size: Any size (automatically scaled to 20x20 pixels)
- Names: Must match exactly (lowercase, .png extension)
- Quality: Higher resolution images look better when scaled down

## Technical Details
- **Grid Size**: 20x20 pixels per cell
- **Screen Resolution**: 800x600 (configurable)
- **Camera Backend**: MediaFoundation via ColorRecognizer
- **Pathfinding**: A* algorithm with Manhattan distance heuristic
- **UI Framework**: Pygame with custom components

## Integration Points
- **color_detection.recognizer**: Camera system integration
- **launcher.py**: Module discovery and execution
- **assets/icons/**: Icon resource directory

## Advanced Features

### Grid System
- **20x20 pixel cells**: Provides precise positioning
- **Visual grid lines**: Subtle overlay to show cell boundaries
- **Smart snapping**: Icons and obstacles align to grid automatically

### Pathfinding Algorithm
- **A* Algorithm**: Finds mathematically optimal shortest path
- **Obstacle avoidance**: Routes around blocked areas automatically  
- **Real-time updates**: Path recalculates instantly when obstacles change
- **Visual feedback**: Green arrows show direction along route

### Camera Integration
- **Live background**: Real-time camera feed behind interface
- **Multiple backends**: Supports various camera types automatically
- **Graceful fallback**: Works with or without camera
- **Overlay transparency**: UI elements visible over camera feed

## Status: Production Ready ✅

### What Works Perfectly
- ✅ Simple keyboard controls (F/B/R/I/E/O/P/M keys)
- ✅ Colored circle icons (easy to see on camera)  
- ✅ Click-to-place locations and obstacles
- ✅ Instant pathfinding with visual arrows
- ✅ Live camera background integration
- ✅ Mode switching with number keys
- ✅ Custom PNG icon support
- ✅ Launcher integration

### Perfect For
- Indoor navigation systems
- Wayfinding applications  
- Interactive maps
- Real-time route planning
- Accessibility navigation
- Emergency evacuation routes

**Ready to use immediately!** 🚀