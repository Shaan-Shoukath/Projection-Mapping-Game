# Indoor Mapping User Guide

## 🗺️ How to Use

Navigate an indoor hall layout with interactive destination selection and pathfinding.

### Getting Started
1. **Launch mapping** from the main launcher
2. **View the hall layout** with various destinations
3. **Click on destinations** to see paths from entrance
4. **Use keyboard shortcuts** for quick navigation

### Navigation Controls
- **1 Key**: Navigation mode - select destinations to find paths
- **2 Key**: Icon placement mode - place new location markers  
- **3 Key**: Block area mode - create obstacles and barriers
- **4 Key**: Set position mode - mark where you are standing
- **5 Key**: Create custom location - design your own places
- **H Key or F1**: Toggle help window with detailed instructions
- **P Key**: Toggle projection mode (clean view for displays)
- **Mouse Click**: Place icons, toggle blocks, or set your position
- **F/B/R/I/E/O/P/M**: Quick keys for different location types
- **C Key**: Clear all icons
- **R Key**: Reset blocked areas
- **ESC Key**: Exit application or close help window

## 🎯 Features

### Interactive Map
- **Live Camera Feed**: Real-time camera background with overlay
- **Your Position**: Orange pulsing circle showing where you stand
- **Destination Icons**: Colored circles for different locations  
- **Path Visualization**: Green arrows show optimal routes from your position
- **Blocked Areas**: Red squares for obstacles and barriers
- **Grid System**: 20x20 pixel precision for accurate placement

### Built-in Help System
- **Press H or F1** to open detailed help window
- **Complete instructions** for all modes and features
- **Quick reference** for keyboard shortcuts
- **Click outside or ESC** to close help window

### Setting Your Position
1. **Press 4** to enter position mode
2. **Click where you're standing** on the camera feed
3. **Orange pulsing circle** appears at your location
4. **Navigation paths** now calculate from your position
5. **Move and update** your position as needed

### Creating Custom Locations
1. **Press 5** to enter custom creation mode
2. **Type the location name** (e.g. "Coffee Shop", "Meeting Room A")
3. **Press TAB** to add emoji/symbol (optional, e.g. ☕, 🏢, 🚗)
4. **Press ENTER** to create professional circular icon
5. **Click on map** to place your custom location
6. **ESC** to cancel at any time

### Projection Mode
- **Press P** to toggle clean projection view
- **No UI elements** shown - perfect for displays/projectors
- **Icons and paths** still visible for navigation
- **Press P again** to return to normal UI mode

### Floor Projection Window
- **Press F** to open dedicated floor projection window
- **Separate window** optimized for floor projectors
- **Larger icons** with better visibility for floor display
- **Frameless window** for seamless projection
- **Press F again** to close projection window

### Available Preset Locations (Quick Keys)
- **F** - Food Court (Red circle)
- **B** - Books/Library (Blue circle)
- **R** - Restroom (Green circle)  
- **I** - Information (Yellow circle)
- **E** - Exit (Purple circle)
- **O** - Office (Cyan circle)
- **P** - Parking (Orange circle)
- **M** - Medical (Pink circle)
- **🚻 Bathroom**: Restroom facilities
- **🏢 Office**: Administrative areas

### Pathfinding System
- **A* Algorithm**: Optimal route calculation
- **Obstacle Avoidance**: Navigate around walls and barriers
- **Visual Arrows**: Clear directional indicators
- **Distance Optimization**: Shortest practical paths

## 🎮 Gameplay

### Selecting Destinations
1. **Click Icons**: Mouse click on any destination marker
2. **Keyboard Navigation**: Use arrow keys to cycle through options
3. **Path Display**: Route appears as red directional arrows
4. **Clear Selection**: Press C to remove current path

### Understanding Paths
- **Red Arrows**: Direction to follow from current position
- **Grid-based**: Movement along hall grid system
- **Optimal Routes**: Calculated for shortest distance
- **Dynamic Updates**: Paths recalculate instantly

## 🔧 Display Features

### Visual Elements
- **Clean Grid**: Easy-to-read hall layout
- **Color-coded Icons**: Different types use distinct colors
- **High Contrast**: Clear visibility for projection
- **Scalable Display**: Adapts to different screen sizes

### Icon System
- **Automatic Loading**: PNG icons loaded if available
- **Fallback Graphics**: Colored rectangles when icons missing
- **Consistent Sizing**: All icons scaled to uniform size
- **Type Recognition**: Visual differentiation by destination type

## 📐 Layout Understanding

### Grid System
- **70x60 Cell Grid**: Detailed hall representation
- **Wall Detection**: Solid barriers shown in layout
- **Open Paths**: Walkable areas for navigation
- **Entrance Point**: Starting location for all routes

### Coordinate System
- **Top-left Origin**: Standard computer graphics coordinates
- **Grid Cells**: Individual movement units
- **Pixel Scaling**: Smooth visual representation
- **Pathfinding Grid**: Optimized for algorithm efficiency

## ⚙️ Troubleshooting

### Path Not Showing
- **Valid Destination**: Ensure destination is accessible
- **Clear Previous**: Press C to clear old paths before selecting new
- **Click Accuracy**: Click directly on destination icons
- **Restart Module**: ESC and relaunch if problems persist

### Performance Issues
- **Close Applications**: Free up system resources
- **Restart Module**: Return to launcher and relaunch
- **Check System**: Ensure sufficient memory available

### Display Problems
- **Screen Resolution**: Ensure adequate display size
- **Graphics Drivers**: Update if visual issues occur
- **Window Focus**: Click window to ensure it has focus

## 🎨 Customization

### Adding Icons
1. **Create PNG files** in `games/mapping/icons/` directory
2. **Name files** to match destination types (e.g., `food.png`)
3. **Use 32x32 pixels** for optimal display
4. **Restart module** to load new icons

### Icon Requirements
- **PNG Format**: Transparent backgrounds recommended
- **Square Aspect**: 32x32 pixels preferred size
- **Clear Design**: Simple, recognizable symbols
- **High Contrast**: Visible against hall background

---

*Explore the indoor mapping system! For technical details, see the [Developer Guide](DEVELOPER_GUIDE.md).*