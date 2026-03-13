# Grid Tic-Tac-Toe - User Guide# Column Tic-Tac-Toe - User Guide# Tic-Tac-Toe User Guide



Complete gameplay instructions for the color-based grid tic-tac-toe game.



## 🎮 Game OverviewComplete guide for playing the column-based tic-tac-toe game with color detection.## 🎮 How to Play



Play classic tic-tac-toe using colored objects detected by your webcam! Hold your assigned color in any grid square for 2 seconds to place your X or O symbol. First player to get 3 in a row wins!



### What Makes This Special## 🎮 Game OverviewPlay tic-tac-toe using colored objects detected by your webcam!

- **No Touching Required**: Use colored objects instead of clicking

- **Real-Time Detection**: Live camera feed shows your moves

- **Grid-Based Placement**: Place symbols exactly where you want them

- **Two-Player Fun**: Each player gets their own colorColumn Tic-Tac-Toe is an innovative twist on the classic game where you use colored objects and a camera instead of clicking cells. Hold your colored object in one of three columns for 2 seconds to automatically place your symbol in the lowest available row of that column.### Equipment Needed



## 🚀 Quick Start Guide- **Red Colored Object** (Player X) - ball, card, toy, etc.



### 1. Launch the Game## 🚀 Quick Start- **Blue Colored Object** (Player O) - ball, card, toy, etc.

```bash

# From the PM GAME folder- **Webcam** (built-in or USB)

python launcher.py

```### 1. Launch the Game- **Good lighting** for color detection



### 2. Select Your Colors```bash

- Click on 2 different colors from the 5 available

- **Player X** gets the first color you select# From project root### Getting Started

- **Player O** gets the second color you select

- Press **Enter** when readypython launcher.py1. **Launch the game** from the main launcher



### 3. Start Playing!# Select "Column Tic-Tac-Toe"2. **Position yourself** in front of the camera

- Hold your color object in any grid square

- Wait for the 2-second timer to complete3. **Hold your colored object** (red for X, blue for O)

- Your symbol appears in that exact position

- Take turns until someone wins!# Or run directly4. **Position object over desired cell** for 2 seconds to make a move



## 📋 Setup Requirementspython games/tic_tac_toe/tic_tac_toe.py



### Equipment Needed```### Game Controls

- **Computer**: Windows, macOS, or Linux with webcam

- **Webcam**: Any USB camera (built-in laptop cameras work great)- **Object Position**: Move colored object to select grid cells

- **Colored Objects**: 2 different colored items from this list:

  - 🔴 **Red**: Tennis ball, apple, red marker### 2. Equipment Setup- **Hold Still**: Keep object in position for 2 seconds to confirm move

  - 🔵 **Blue**: Blue ball, blue marker, blue toy

  - 🟢 **Green**: Lime, green ball, green marker- **Camera**: Any webcam (built-in or USB)- **R Key**: Restart the game

  - 🟡 **Yellow**: Tennis ball, banana, yellow marker

  - 🟠 **Orange**: Orange fruit, orange ball, orange marker- **Colored Objects**: 2 different colored items from:- **ESC Key**: Return to launcher



### Room Setup  - Red objects (red ball, apple, red marker)

- **Good Lighting**: Natural daylight works best

- **Clear Background**: Remove other colored objects from camera view  - Blue objects (blue ball, blue marker, blue toy)## 🎯 Gameplay

- **Stable Camera**: Position camera to see your play area clearly

- **Comfortable Distance**: Sit 2-3 feet from camera  - Green objects (green ball, lime, green marker)



## 🎯 How to Play  - Yellow objects (tennis ball, banana, yellow marker)### Making Moves



### Color Selection Phase  - Orange objects (orange, orange ball, orange marker)1. **Your Turn**: Check the display to see whose turn it is



1. **Launch Game**: Run launcher and select "Grid Tic-Tac-Toe"- **Lighting**: Good lighting conditions (natural light preferred)2. **Position Object**: Move your colored object over an empty cell

2. **Choose Colors**: Click on exactly 2 colors

   - First click = Player X's color3. **Wait for Confirmation**: Green progress bar will fill up

   - Second click = Player O's color

3. **Confirm Selection**: Press Enter to start the game### 3. Camera Positioning4. **Move Confirmed**: Your symbol (X or O) appears in the cell



### Gameplay Phase- Position camera to see clearly in front of you



#### Making Your Move- Ensure camera can see the full area where you'll hold objects### Winning

1. **Check Current Player**: Look at the game display to see whose turn it is

2. **Position Your Object**: Hold your colored object over the grid square where you want to place your symbol- Camera will automatically configure to 640x640 resolution- **Three in a Row**: Get three of your symbols horizontally, vertically, or diagonally

3. **Wait for Timer**: Hold steady for 2 seconds - you'll see a countdown timer

4. **Symbol Placed**: Your X or O appears in that exact grid position- The screen will show a 3x3 grid overlay dividing the view into 3 columns- **Winner Display**: Game announces the winner and highlights winning line

5. **Switch Turns**: The other player now takes their turn

- **Restart**: Press R to play again

#### Grid Layout

```## 🎯 How to Play

┌─────┬─────┬─────┐

│(0,0)│(0,1)│(0,2)│  Top Row### Visual Feedback

├─────┼─────┼─────┤

│(1,0)│(1,1)│(1,2)│  Middle Row  ### Phase 1: Color Selection- **Progress Bars**: Show move confirmation progress

├─────┼─────┼─────┤

│(2,0)│(2,1)│(2,2)│  Bottom Row1. **Choose Colors**: Click on exactly 2 colors from the 5 available- **Grid Overlay**: Camera feed shows game grid alignment

└─────┴─────┴─────┘

```   - First selected color = Player X- **Player Status**: Current player displayed on both screens



#### Winning Conditions   - Second selected color = Player O- **Detection Circles**: Your object position shown with colored circles

Get **3 in a row** in any direction:

- **Horizontal**: Any row (top, middle, bottom)2. **Confirm Selection**: Press Enter when you have selected 2 colors

- **Vertical**: Any column (left, center, right)  

- **Diagonal**: Corner to corner (either direction)3. **Game Starts**: Camera window opens with game board## 📺 Dual Screen Setup



## 🎮 Game Controls



### During Color Selection### Phase 2: Gameplay### Game Board Window

- **Mouse Click**: Select/deselect colors

- **Enter**: Start game (when 2 colors selected)1. **Take Turns**: - **Clean Display**: White background with black grid

- **Escape**: Exit to launcher

   - Player X goes first (uses first selected color)- **Large Symbols**: Easy-to-see X and O markers

### During Gameplay

- **Colored Objects**: Make moves by holding in grid squares   - Players alternate turns automatically- **Status Text**: Current player and game state

- **R Key**: Reset current game (start over)

- **Escape**: Exit to launcher2. **Make Moves**:- **Projection Ready**: Optimized for projector display



### Camera Display   - Hold your color object in any of the 3 columns

- **White Grid Lines**: Show 3x3 play area

- **Colored Circles**: Show detected objects   - Keep it steady for 2 seconds### Camera Feed Window

- **Timer Text**: Shows countdown for each position

- **Current Player**: Displays whose turn it is   - Symbol automatically places in lowest available row of that column- **Live Video**: See yourself and hat detection



## 🏆 Winning the Game3. **Win Condition**: Get 3 of your symbols in a row (horizontal, vertical, or diagonal)- **Grid Overlay**: Visual guide for cell positions  



### Victory Conditions- **Detection Feedback**: Colored circles show hat recognition

- **3 in a Row**: First player to align 3 symbols wins

- **Tie Game**: All 9 squares filled with no winner## 📺 Interface Guide- **Confidence Scores**: Detection quality indicators



### What Happens When You Win

- Victory message displays

- Game board shows final state### Game Windows## ⚙️ Setup Tips

- Press **R** to play again

- Press **Escape** to return to launcher



## 🔧 Tips for Better Gameplay#### 1. Pygame Window (Game Board)### Camera Positioning



### Optimal Object Selection- **3x3 Grid**: Shows current game state with X and O symbols- **Stable Mount**: Keep camera steady for consistent detection

- **Size Matters**: Tennis ball sized objects work best

- **Solid Colors**: Avoid patterns, stripes, or multiple colors- **Current Player**: Displays whose turn it is and their color- **Good Angle**: Position camera to see entire play area

- **Good Contrast**: Choose objects that stand out against your background

- **Clean Objects**: Dirty or faded colors may not detect well- **Game Status**: Shows winner or tie when game ends- **Avoid Obstruction**: Keep camera view clear of obstacles



### Camera Positioning- **Instructions**: Controls and gameplay tips

- **Eye Level**: Position camera at table level for best angle

- **Stable Mount**: Use a tripod or stable surface### Lighting Setup

- **Good Distance**: 2-3 feet from play area works well

- **Avoid Shadows**: Position lights to minimize shadows on play area#### 2. OpenCV Window (Camera Feed)- **Even Illumination**: Avoid shadows and dark spots



### Lighting Setup- **Live Camera**: Real-time video feed- **Sufficient Brightness**: Ensure hats are clearly visible

- **Natural Light**: Daylight from windows is ideal

- **Even Lighting**: Avoid harsh shadows or bright spots- **Grid Overlay**: White lines showing 3 columns- **Minimize Glare**: Reduce reflections that interfere with detection

- **Avoid Backlighting**: Don't sit with bright light behind you

- **Test Colors**: Check that your objects are detected clearly- **Detection Markers**: Colored circles show detected objects



### Gameplay Strategy- **Timer Display**: Shows countdown when object detected in column### Hat Selection

- **Hold Steady**: Keep objects still during the 2-second timer

- **Plan Ahead**: Think about blocking your opponent- **Current Player Info**: Shows whose turn and what color to use- **Solid Colors**: Use pure red and blue hats

- **Quick Moves**: Place objects confidently and hold steady

- **Clear Area**: Keep unused objects away from the camera view- **Good Contrast**: Avoid patterns or mixed colors



## 🚨 Troubleshooting### Visual Indicators- **Proper Fit**: Secure hats that won't fall off during play



### Camera Issues



#### "Camera not found" Error#### Detection Markers## 🔧 Troubleshooting

1. **Check Connections**: Ensure webcam is plugged in properly

2. **Close Other Apps**: Exit Skype, Zoom, or other camera applications- **Colored Circles**: Mark detected objects in real-time

3. **Try Different Cameras**: If you have multiple cameras, try different ones

4. **Restart Application**: Close and reopen the game- **Color Labels**: Text showing detected color name### Hat Not Detected



#### Black or Gray Camera Window- **Timer Text**: "Col X: Y.Xs" showing countdown per column- **Check Lighting**: Improve room lighting conditions

1. **Update Drivers**: Install latest camera drivers

2. **Check Permissions**: Allow camera access in system settings- **Remove Distractions**: Remove other red/blue objects from view

3. **Test Camera**: Try camera in other applications first

4. **Different USB Port**: Try connecting camera to different USB port#### Grid System- **Hat Quality**: Use solid-colored hats without logos or patterns



### Detection Issues- **Column 0**: Left third of camera view- **Camera Focus**: Ensure camera can focus clearly on hats



#### Colors Not Being Detected- **Column 1**: Center third of camera view  

1. **Improve Lighting**: Move to area with better lighting

2. **Check Object Size**: Use larger objects (tennis ball size minimum)- **Column 2**: Right third of camera view### Move Not Registering

3. **Remove Background Colors**: Hide other objects of same colors

4. **Clean Objects**: Wipe dirt or dust off colored objects- **White Lines**: Visual guides for column boundaries- **Hold Steady**: Keep hat still for full 2 seconds



#### Wrong Colors Being Detected- **Grid Position**: Ensure hat is within correct cell boundaries

1. **Check Selected Colors**: Make sure you selected the right colors

2. **Remove Interference**: Hide other objects of similar colors## 🎮 Controls- **Player Turn**: Check that it's your turn to move

3. **Better Lighting**: Improve room lighting for accurate color detection

4. **Different Objects**: Try different colored objects- **Cell Availability**: Verify the cell is empty



#### Timer Not Starting### During Color Selection

1. **Hold Object Steady**: Keep object very still in the grid square

2. **Right Color**: Ensure you're using your assigned color- **Mouse Click**: Select/deselect colors### Performance Issues

3. **Correct Turn**: Check that it's actually your turn

4. **Clear Detection**: Make sure object is clearly visible- **Enter**: Start game (when 2 colors selected)- **Close Apps**: Close other applications using camera



### Gameplay Issues- **ESC**: Exit to launcher- **Restart Game**: Press R to restart if game becomes unresponsive



#### Symbol Placed in Wrong Location- **Restart Application**: Exit and relaunch if problems persist

- **Grid Understanding**: Remember the grid squares correspond to camera view

- **Hold Position**: Keep object centered in desired grid square### During Gameplay

- **Wait for Timer**: Don't move object until timer completes

- **Colored Objects**: Hold in columns to make moves### Camera Feed Problems

#### Game Not Responding

1. **Check Window Focus**: Click on game window to make it active- **R Key**: Reset current game- **Camera Permission**: Ensure application has camera access

2. **Restart Game**: Press R to reset or Escape to restart

3. **Close and Reopen**: Exit to launcher and start again- **ESC Key**: Exit to launcher- **Camera Connection**: Check webcam connection and drivers



## 🎨 Advanced Tips- **Other Applications**: Close other apps that might use camera



### Color Combinations That Work Well## 💡 Tips for Best Experience

- **Red + Blue**: High contrast, easy to distinguish

- **Green + Orange**: Good separation in color spectrum  ## 🎊 Game Features

- **Yellow + Blue**: Bright visibility

- **Red + Green**: Classic contrast (avoid if colorblind)### Camera Setup



### Environmental Optimization- **Distance**: Position camera 2-3 feet away### Move Confirmation System

- **Consistent Background**: Use plain white or light background

- **Minimize Distractions**: Keep play area clean and simple- **Height**: Camera at chest level works well- **2-Second Hold**: Prevents accidental moves

- **Test Setup**: Do a quick test before starting serious games

- **Backup Objects**: Have extra colored objects in case one stops working- **Stability**: Keep camera steady during gameplay- **Visual Progress**: Green bars show confirmation progress



### Competitive Play- **Background**: Plain background helps detection- **Audio Feedback**: Optional sound effects for moves

- **Fair Selection**: Let players choose their preferred colors

- **Lighting Check**: Ensure both colors detect equally well- **Smooth Gameplay**: Reliable move detection

- **Practice Round**: Do a quick test game to verify everything works

- **Clear Rules**: Agree on timer duration and detection requirements### Object Selection



## 🎯 Game Variants- **Size**: Tennis ball size or larger objects work best### Projection Mapping



### Speed Mode- **Color**: Use objects with solid, saturated colors- **Dual Windows**: Separate game board and camera feed

- Reduce timer to 1 second for faster games

- Requires very steady hands and quick thinking- **Texture**: Avoid patterned or reflective objects- **High Contrast**: White background for clear projection



### Challenge Mode  - **Quantity**: Have multiple objects of each color as backups- **Large Elements**: Easy visibility from distance

- Use less common color combinations

- Play in varying lighting conditions- **Clean Interface**: Minimal distractions for projected display

- Use smaller objects for added difficulty

### Lighting Conditions

### Tournament Play

- Best of 3 or 5 games- **Natural Light**: Windows provide best lighting### Accessibility

- Alternate who goes first each game

- Keep score across multiple sessions- **Avoid Shadows**: Ensure objects are well-lit- **Large Text**: Easy-to-read status information



## 📊 Performance Tips- **Consistent**: Keep lighting steady throughout game- **Color Coding**: Red and blue for easy player identification



### For Smooth Gameplay- **No Direct Flash**: Avoid camera flash or bright spotlights- **Visual Feedback**: Clear progress indicators

- **Close Unnecessary Programs**: Free up computer resources

- **Good Internet**: Ensure stable connection for best performance  - **Simple Controls**: Just hold hat position to play

- **Updated Software**: Keep camera drivers and Python updated

- **Clear Cache**: Restart computer if game becomes sluggish### Gameplay Strategy



### For Better Detection- **Hold Steady**: Keep objects still for full 2 seconds## 📖 Advanced Usage

- **Consistent Objects**: Use the same objects throughout play session

- **Stable Lighting**: Avoid changing light conditions during play- **Clear View**: Ensure camera can see your object clearly  

- **Clean Lens**: Keep camera lens clean and unobstructed

- **Test Regularly**: Verify colors detect properly before each game- **Column Strategy**: Think about column placement like Connect Four### Multiple Games



## 🔄 Maintenance- **Quick Moves**: Have your object ready when it's your turn- **Quick Restart**: Press R for immediate new game



### Regular Checks- **Score Tracking**: Keep track of wins manually

- **Camera Lens**: Clean lens regularly for clear image

- **Object Condition**: Replace faded or damaged colored objects## 🚨 Troubleshooting- **Tournament Play**: Organize multiple rounds

- **Software Updates**: Keep game and dependencies updated

- **Performance**: Monitor for any slowdowns or issues



### Backup Plans### Common Issues### Custom Setup

- **Extra Objects**: Keep spare colored objects available

- **Alternative Camera**: Have backup webcam if possible- **Lighting Adjustment**: Optimize room setup for best detection

- **Lighting Options**: Multiple light sources for different conditions

#### No Color Detection- **Camera Angle**: Find optimal position for your play area

## 📞 Support

**Problem**: Objects not being detected- **Hat Selection**: Choose best colors for your environment

### Getting Help

- **Check Documentation**: Review this guide and technical docs**Solutions**:

- **Test Environment**: Verify camera, lighting, and objects work properly

- **Update Software**: Ensure all dependencies are current- Check if object matches selected color exactly---

- **Community**: Share tips and solutions with other players

- Improve lighting conditions

### Reporting Issues

When reporting problems, include:- Use larger objects (tennis ball size minimum)*Have fun playing hat-controlled tic-tac-toe! For technical details and customization, see the [Developer Guide](DEVELOPER_GUIDE.md).*

- Your operating system and camera model- Remove other objects of same color from view

- Lighting conditions and room setup- Hold object steadier

- Colors and objects you're using

- Specific error messages or behaviors#### Timer Not Starting

**Problem**: Object detected but no countdown

---**Solutions**:

- Ensure object is in correct column

## 🎉 Enjoy Playing!- Hold object more steady

- Check if it's your turn (right color)

**Grid Tic-Tac-Toe** brings classic gameplay into the modern world with computer vision technology. Have fun, experiment with different setups, and enjoy this unique twist on the timeless game!- Verify object is large enough to detect



**🎮 Ready to play?** Launch the game and start your first match today!#### Camera Issues
**Problem**: Gray window or no camera feed
**Solutions**:
- Close other applications using camera
- Try different camera (if multiple available)
- Update camera drivers
- Restart application
- Check camera permissions

---

**🎮 Ready to play?** Grab two colored objects and start your first game of Column Tic-Tac-Toe!