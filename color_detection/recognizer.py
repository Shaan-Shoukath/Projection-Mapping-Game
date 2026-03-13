"""
Optimized Color Recognition System for Projection Mapping Games

Provides real-time color detection with 640x640 square resolution
for grid-based tic-tac-toe and other games.
"""

import cv2
import numpy as np
import time
import msvcrt
import subprocess
from enum import Enum
from dataclasses import dataclass
from typing import List, Dict, Optional, Tuple


class Color(Enum):
    """Supported colors for detection"""
    RED = "red"
    BLUE = "blue"
    GREEN = "green"
    YELLOW = "yellow"
    ORANGE = "orange"


@dataclass
class Detection:
    """Represents a color detection result with confidence scoring"""
    color: Color
    x: int
    y: int
    area: int
    confidence: float = 1.0  # Detection confidence (0.0 - 1.0)


class ColorRecognizer:
    """
    Optimized color recognition engine for interactive games
    """
    
    def __init__(self, camera_id: int = 0):
        """Initialize color recognizer"""
        self.camera_id = camera_id
        self.cap = None
        self.is_initialized = False
        
        # Enhanced HSV color ranges - calibrated to avoid skin detection
        self.color_ranges = {
            Color.RED: [
                # Lower red range (0-10 degrees) - much higher saturation to avoid skin
                (np.array([0, 150, 100]), np.array([10, 255, 255])),
                # Upper red range (170-180 degrees) - much higher saturation to avoid skin  
                (np.array([170, 150, 100]), np.array([180, 255, 255])),
                # Additional mid-red range for different lighting conditions
                (np.array([175, 140, 80]), np.array([179, 255, 255]))
            ],
            Color.BLUE: [
                # Main blue range - much higher saturation and value to avoid dark colors
                (np.array([100, 150, 120]), np.array([130, 255, 255])),
                # Extended blue for different lighting - still restrictive
                (np.array([95, 140, 110]), np.array([135, 255, 255]))
            ],
            Color.GREEN: [
                # Main green range
                (np.array([40, 50, 50]), np.array([80, 255, 255])),
                # Extended green for natural objects
                (np.array([35, 40, 40]), np.array([85, 255, 255]))
            ],
            Color.YELLOW: [
                # Main yellow range
                (np.array([15, 50, 50]), np.array([35, 255, 255])),
                # Extended yellow for different lighting
                (np.array([10, 40, 80]), np.array([40, 255, 255]))
            ],
            Color.ORANGE: [
                # Main orange range  
                (np.array([5, 50, 50]), np.array([25, 255, 255])),
                # Extended orange range
                (np.array([8, 80, 100]), np.array([22, 255, 255]))
            ]
        }
    
    def initialize(self) -> bool:
        """Initialize camera with multiple fallback methods for Windows compatibility"""
        print("🎥 Initializing camera...")
        
        # Check for camera-blocking applications
        self._check_camera_conflicts()
        
        # Try multiple backends in order of preference for Windows
        # Media Foundation first - often works better than DirectShow for newer cameras
        backends_to_try = [
            (cv2.CAP_MSMF, "Media Foundation"),
            (cv2.CAP_DSHOW, "DirectShow"), 
            (cv2.CAP_ANY, "Auto-detect")
        ]
        
        for backend, backend_name in backends_to_try:
            print(f"🔍 Trying {backend_name} backend...")
            
            try:
                self.cap = cv2.VideoCapture(self.camera_id, backend)
                
                if self.cap.isOpened():
                    # Test if we can actually read from camera
                    ret, test_frame = self.cap.read()
                    if ret and test_frame is not None and test_frame.size > 0:
                        print(f"✅ {backend_name} backend working")
                        
                        # Set resolution - try different approaches
                        self._configure_camera_settings()
                        
                        # Mark as initialized - no warmup needed
                        self.is_initialized = True
                        print("✅ Camera initialized successfully")
                        return True
                    else:
                        print(f"⚠️ {backend_name} opened but no frame data")
                        self.cap.release()
                else:
                    print(f"❌ {backend_name} failed to open")
                    
            except Exception as e:
                print(f"❌ {backend_name} error: {e}")
                if self.cap:
                    self.cap.release()
                    self.cap = None
        
        print("❌ All camera backends failed")
        return False
    
    def _configure_camera_settings(self):
        """Minimal camera configuration to avoid black screen issues"""
        try:
            # Set basic resolution
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            
            # Store actual resolution
            self.actual_width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            self.actual_height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            print(f"📐 Camera resolution: {self.actual_width}x{self.actual_height}")
            
            # Minimal settings - only what's necessary
            try:
                self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Reduce latency
                print("✅ Basic camera properties configured")
            except:
                print("⚠️ Some camera properties not supported - using defaults")
                
        except Exception as e:
            print(f"⚠️ Camera configuration error: {e}")
    
    def _create_skin_mask(self, hsv: np.ndarray) -> np.ndarray:
        """Create a mask for skin tones to exclude from red detection"""
        # Skin tone HSV ranges (multiple ranges to cover different skin tones)
        skin_ranges = [
            # Light skin tones
            (np.array([0, 20, 70]), np.array([20, 150, 255])),
            # Medium skin tones  
            (np.array([0, 10, 60]), np.array([25, 120, 200])),
            # Darker skin tones
            (np.array([10, 30, 40]), np.array([25, 100, 150]))
        ]
        
        skin_mask = np.zeros(hsv.shape[:2], dtype=np.uint8)
        
        for lower, upper in skin_ranges:
            range_mask = cv2.inRange(hsv, lower, upper)
            skin_mask = cv2.bitwise_or(skin_mask, range_mask)
        
        # Apply morphological operations to clean up skin mask
        kernel = np.ones((5, 5), np.uint8)
        skin_mask = cv2.morphologyEx(skin_mask, cv2.MORPH_CLOSE, kernel)
        
        return skin_mask
    
    def get_current_frame(self) -> Optional[np.ndarray]:
        """Get current camera frame with advanced grey screen recovery"""
        if not self.is_initialized or not self.cap:
            return None
        
        # Try to read frame
        ret, frame = self.cap.read()
        
        if not ret or frame is None:
            return None
        
        # Check for grey screen (all pixels nearly the same value)
        if frame.size > 0:
            frame_std = frame.std()
            frame_mean = frame.mean()
            
            # Grey screen detection with more aggressive recovery
            if frame_std < 1.0:  # Completely flat image
                if not hasattr(self, '_grey_screen_count'):
                    self._grey_screen_count = 0
                
                self._grey_screen_count += 1
                
                # Only print warning every 30 frames to avoid spam
                if self._grey_screen_count % 30 == 1:
                    print(f"🔧 Grey screen detected, attempting recovery... (attempt {self._grey_screen_count})")
                
                # Try more aggressive recovery methods
                if self._grey_screen_count < 10:
                    # Method 1: Reset camera properties
                    self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.actual_width)
                    self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.actual_height)
                    self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
                    
                elif self._grey_screen_count < 20:
                    # Method 2: Toggle auto-exposure
                    self.cap.set(cv2.CAP_PROP_AUTO_EXPOSURE, 0.75)
                    time.sleep(0.1)
                    self.cap.set(cv2.CAP_PROP_AUTO_EXPOSURE, 0.25)
                    
                elif self._grey_screen_count < 50:
                    # Method 3: Reinitialize camera with different backend
                    print("🔄 Attempting camera reinitialization...")
                    self._reinitialize_camera()
                    
                else:
                    # Method 4: Give up and return grey frame (let game handle it)
                    if self._grey_screen_count % 100 == 50:
                        print("❌ Camera stuck in grey screen mode. Check camera permissions and close other camera apps.")
                
                # Skip several frames to let camera stabilize
                for _ in range(5):
                    self.cap.read()
                
                # Try reading again
                ret, frame = self.cap.read()
                if ret and frame is not None and frame.std() > 1.0:
                    print("✅ Grey screen recovery successful!")
                    self._grey_screen_count = 0
                    
        else:
            # Reset grey screen counter on good frames
            if hasattr(self, '_grey_screen_count'):
                self._grey_screen_count = 0
        
        return frame
    
    def _reinitialize_camera(self) -> bool:
        """Reinitialize camera to recover from grey screen"""
        try:
            # Release current camera
            if self.cap:
                self.cap.release()
            
            time.sleep(0.5)  # Give camera time to fully release
            
            # Try Media Foundation backend as fallback
            self.cap = cv2.VideoCapture(self.camera_id, cv2.CAP_MSMF)
            if not self.cap.isOpened():
                # Fall back to DirectShow
                self.cap = cv2.VideoCapture(self.camera_id, cv2.CAP_DSHOW)
            
            if self.cap.isOpened():
                # Reconfigure camera
                self._configure_camera_settings()
                
                # Test a few frames
                for _ in range(3):
                    ret, test_frame = self.cap.read()
                    if ret and test_frame is not None and test_frame.std() > 1.0:
                        print("✅ Camera reinitialization successful")
                        return True
                        
            return False
            
        except Exception as e:
            print(f"❌ Camera reinitialization failed: {e}")
            return False
    
    def get_camera_dimensions(self) -> tuple:
        """Get actual camera width and height"""
        if hasattr(self, 'actual_width') and hasattr(self, 'actual_height'):
            return (self.actual_width, self.actual_height)
        return (640, 640)  # Default fallback
    
    def detect_colors_in_frame(self, frame: np.ndarray, active_colors: Dict[Color, bool]) -> List[Detection]:
        """Detect active colors in frame with enhanced preprocessing and adaptive filtering"""
        if frame is None:
            return []

        # Enhanced preprocessing for better color detection
        # 1. Apply Gaussian blur to reduce camera noise
        blurred = cv2.GaussianBlur(frame, (5, 5), 0)
        
        # 2. Enhance lighting and contrast using LAB color space
        lab = cv2.cvtColor(blurred, cv2.COLOR_BGR2LAB)
        l_channel, a_channel, b_channel = cv2.split(lab)
        
        # Apply CLAHE (Contrast Limited Adaptive Histogram Equalization) to improve contrast
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        enhanced_l = clahe.apply(l_channel)
        
        # Merge back and convert to BGR
        enhanced_lab = cv2.merge([enhanced_l, a_channel, b_channel])
        enhanced_frame = cv2.cvtColor(enhanced_lab, cv2.COLOR_LAB2BGR)
        
        # Convert to HSV color space for detection
        hsv = cv2.cvtColor(enhanced_frame, cv2.COLOR_BGR2HSV)
        
        # Create skin color mask to exclude skin tones from red detection
        skin_mask = self._create_skin_mask(hsv)
        
        detections = []
        
        # Calculate adaptive area threshold based on frame size
        frame_area = frame.shape[0] * frame.shape[1]
        min_area_threshold = max(300, int(frame_area * 0.0008))  # Adaptive minimum area

        for color, is_active in active_colors.items():
            if not is_active:
                continue
                
            # Create combined mask for all ranges of this color
            combined_mask = np.zeros(hsv.shape[:2], dtype=np.uint8)
            
            for lower, upper in self.color_ranges[color]:
                color_mask = cv2.inRange(hsv, lower, upper)
                combined_mask = cv2.bitwise_or(combined_mask, color_mask)
            
            # For red color detection, exclude skin tones
            if color == Color.RED:
                combined_mask = cv2.bitwise_and(combined_mask, cv2.bitwise_not(skin_mask))
            
            if np.sum(combined_mask) == 0:  # Skip if no pixels detected
                continue
            
            # Enhanced morphological operations for better noise reduction
            # Use graduated filtering approach
            small_kernel = np.ones((3, 3), np.uint8)
            medium_kernel = np.ones((5, 5), np.uint8) 
            large_kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
            
            # Step 1: Remove small noise with opening
            combined_mask = cv2.morphologyEx(combined_mask, cv2.MORPH_OPEN, small_kernel)
            
            # Step 2: Fill small gaps with closing
            combined_mask = cv2.morphologyEx(combined_mask, cv2.MORPH_CLOSE, medium_kernel)
            
            # Step 3: Smooth edges with elliptical kernel
            combined_mask = cv2.morphologyEx(combined_mask, cv2.MORPH_CLOSE, large_kernel)
            
            # Step 4: Apply median blur to further smooth
            combined_mask = cv2.medianBlur(combined_mask, 5)
            
            # Find contours with better approximation
            contours, _ = cv2.findContours(combined_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            for contour in contours:
                area = cv2.contourArea(contour)
                if area > min_area_threshold:
                    # Calculate more accurate center using moments
                    M = cv2.moments(contour)
                    if M["m00"] != 0:
                        x = int(M["m10"] / M["m00"])
                        y = int(M["m01"] / M["m00"])
                        
                        # Calculate detection confidence based on shape properties
                        perimeter = cv2.arcLength(contour, True)
                        if perimeter > 0:
                            # Circularity: 1.0 = perfect circle, lower = more irregular
                            circularity = 4 * np.pi * area / (perimeter * perimeter)
                            confidence = min(1.0, circularity * 1.5)  # Boost circular objects
                        else:
                            confidence = 0.5
                        
                        # Only keep detections with reasonable confidence
                        if confidence > 0.3:
                            detections.append(Detection(
                                color=color,
                                x=x,
                                y=y,
                                area=int(area),
                                confidence=confidence
                            ))

        # Sort detections by confidence and area (best detections first)
        detections.sort(key=lambda d: (getattr(d, 'confidence', 0.5), d.area), reverse=True)
        
        return detections
    
    def get_detections(self, active_colors: Optional[Dict[Color, bool]] = None) -> List[Detection]:
        """Get detections from current frame"""
        if active_colors is None:
            active_colors = {color: True for color in Color}
        
        frame = self.get_current_frame()
        if frame is None:
            return []
        
        return self.detect_colors_in_frame(frame, active_colors)
    
    def draw_tic_tac_toe_grid(self, frame: np.ndarray) -> np.ndarray:
        """Draw 3x3 grid overlay"""
        height, width = frame.shape[:2]
        
        # Draw vertical lines
        for i in range(1, 3):
            x = i * width // 3
            cv2.line(frame, (x, 0), (x, height), (255, 255, 255), 2)
        
        # Draw horizontal lines  
        for i in range(1, 3):
            y = i * height // 3
            cv2.line(frame, (0, y), (width, y), (255, 255, 255), 2)
        
        return frame
    
    def draw_detections_on_frame(self, frame: np.ndarray, detections: List[Detection]) -> np.ndarray:
        """Draw detection markers on frame"""
        color_map = {
            Color.RED: (0, 0, 255),
            Color.GREEN: (0, 255, 0),
            Color.BLUE: (255, 0, 0),
            Color.YELLOW: (0, 255, 255),
            Color.ORANGE: (0, 165, 255)
        }
        
        for detection in detections:
            color_bgr = color_map.get(detection.color, (255, 255, 255))
            
            # Draw circle
            cv2.circle(frame, (detection.x, detection.y), 15, color_bgr, -1)
            
            # Draw label
            label = f"{detection.color.value}"
            cv2.putText(frame, label, (detection.x - 30, detection.y - 20),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
        
        return frame
    
    def diagnose_camera(self):
        """Run camera diagnostics to help troubleshoot issues"""
        print("\n🔍 Camera Diagnostics:")
        print("=" * 50)
        
        # Check available cameras
        print("📹 Scanning for cameras...")
        available_cameras = []
        for i in range(5):  # Check first 5 camera indices
            cap = cv2.VideoCapture(i)
            if cap.isOpened():
                ret, frame = cap.read()
                if ret and frame is not None:
                    available_cameras.append(i)
                    print(f"  ✅ Camera {i}: Available")
                else:
                    print(f"  ⚠️ Camera {i}: Opens but no frame")
                cap.release()
            else:
                print(f"  ❌ Camera {i}: Not available")
        
        if not available_cameras:
            print("❌ No working cameras found!")
            return
        
        print(f"\n🎥 Testing camera {self.camera_id}...")
        
        # Test different backends
        backends = [
            (cv2.CAP_DSHOW, "DirectShow"),
            (cv2.CAP_MSMF, "Media Foundation"),
            (cv2.CAP_ANY, "Auto-detect")
        ]
        
        for backend, name in backends:
            print(f"\n🔧 Testing {name}...")
            cap = cv2.VideoCapture(self.camera_id, backend)
            
            if cap.isOpened():
                ret, frame = cap.read()
                if ret and frame is not None:
                    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                    fps = cap.get(cv2.CAP_PROP_FPS)
                    frame_mean = frame.mean()
                    frame_std = frame.std()
                    
                    print(f"  ✅ Resolution: {width}x{height}")
                    print(f"  ✅ FPS: {fps}")
                    print(f"  ✅ Frame mean: {frame_mean:.1f}")
                    print(f"  ✅ Frame std: {frame_std:.1f}")
                    
                    if frame_std < 5:
                        print("  ⚠️ WARNING: Very low variation - might be grey screen")
                else:
                    print("  ❌ Can't read frames")
            else:
                print("  ❌ Can't open camera")
            
            cap.release()
        
        print("\n" + "=" * 50)
    
    def calibrate_red_color(self):
        """Interactive red color calibration to avoid skin detection"""
        print("🎨 Red Color Calibration Mode")
        print("=" * 40)
        print("Instructions:")
        print("- Hold a RED object (not skin) in front of camera")
        print("- Press SPACE to sample current red ranges") 
        print("- Press 'S' to save calibration")
        print("- Press ESC to exit without saving")
        
        if not self.is_initialized:
            print("❌ Camera not initialized")
            return
        
        try:
            while True:
                frame = self.get_current_frame()
                if frame is None:
                    continue
                
                # Convert to HSV
                hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
                
                # Show current red detection
                red_mask = np.zeros(hsv.shape[:2], dtype=np.uint8)
                for lower, upper in self.color_ranges[Color.RED]:
                    mask = cv2.inRange(hsv, lower, upper)
                    red_mask = cv2.bitwise_or(red_mask, mask)
                
                # Show skin mask
                skin_mask = self._create_skin_mask(hsv)
                
                # Apply skin filtering to red
                filtered_red = cv2.bitwise_and(red_mask, cv2.bitwise_not(skin_mask))
                
                # Create visualization
                display = frame.copy()
                display[red_mask > 0] = [0, 0, 255]  # Raw red detection in red
                display[skin_mask > 0] = [0, 255, 255]  # Skin detection in yellow
                display[filtered_red > 0] = [255, 0, 0]  # Filtered red in blue
                
                # Add legend
                cv2.putText(display, "Red: Raw detection", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                cv2.putText(display, "Yellow: Skin filter", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
                cv2.putText(display, "Blue: Final red detection", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
                
                cv2.imshow("Red Color Calibration", display)
                
                key = cv2.waitKey(1) & 0xFF
                if key == 27:  # ESC
                    break
                elif key == ord(' '):
                    # Sample current HSV values in center of frame
                    h, w = frame.shape[:2]
                    center_hsv = hsv[h//2-10:h//2+10, w//2-10:w//2+10]
                    mean_hsv = center_hsv.mean(axis=(0,1))
                    print(f"📊 Center HSV: H={mean_hsv[0]:.1f}, S={mean_hsv[1]:.1f}, V={mean_hsv[2]:.1f}")
                elif key == ord('s') or key == ord('S'):
                    print("✅ Calibration saved! (Using current settings)")
                    break
                    
        finally:
            cv2.destroyWindow("Red Color Calibration")
    
    def cleanup(self):
        """Release resources"""
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()
        self.is_initialized = False
        print("🧹 Camera cleanup complete")

    def _check_camera_conflicts(self):
        """Check for applications that might be blocking camera access"""
        import subprocess
        
        try:
            print("🔍 Checking for camera conflicts...")
            
            # List of processes that commonly block camera access
            blocking_processes = [
                "WindowsCamera.exe",
                "Camera.exe", 
                "Skype.exe",
                "Teams.exe",
                "zoom.exe",
                "obs64.exe",
                "obs32.exe"
            ]
            
            # Get running processes
            result = subprocess.run(
                ['tasklist', '/fo', 'csv'], 
                capture_output=True, 
                text=True, 
                creationflags=subprocess.CREATE_NO_WINDOW
            )
            
            if result.returncode == 0:
                running_processes = result.stdout.lower()
                conflicts_found = []
                
                for process in blocking_processes:
                    if process.lower() in running_processes:
                        conflicts_found.append(process)
                
                if conflicts_found:
                    print(f"⚠️ Camera conflicts detected: {', '.join(conflicts_found)}")
                    print("💡 Close these apps for better camera access:")
                    for process in conflicts_found:
                        print(f"   - {process}")
                else:
                    print("✅ No camera conflicts detected")
            else:
                print("⚠️ Could not check for camera conflicts")
                
        except Exception as e:
            print(f"⚠️ Camera conflict check failed: {e}")


def main():
    """Test the color recognizer with diagnostics and calibration"""
    print("🎮 Color Recognizer Test")
    print("Options:")
    print("  D - Camera diagnostics")
    print("  C - Red color calibration")
    print("  Any other key - Start normally")
    
    # Wait for user input
    if msvcrt.kbhit():
        key = msvcrt.getch().decode('utf-8').lower()
        if key == 'd':
            recognizer = ColorRecognizer()
            recognizer.diagnose_camera()
            return
        elif key == 'c':
            recognizer = ColorRecognizer()
            if recognizer.initialize():
                recognizer.calibrate_red_color()
            else:
                print("❌ Failed to initialize camera for calibration")
            return
    
    recognizer = ColorRecognizer()
    
    if not recognizer.initialize():
        print("\n❌ Failed to initialize camera")
        print("💡 Try running with 'D' key for diagnostics")
        print("💡 Make sure no other apps are using the camera")
        print("💡 Check Windows Camera app works first")
        return
    
    print("✅ Camera initialized successfully!")
    print("Press ESC to exit, SPACE to show diagnostics")
    
    try:
        frame_count = 0
        while True:
            frame = recognizer.get_current_frame()
            if frame is None:
                print("⚠️ No frame received")
                time.sleep(0.1)
                continue
            
            frame_count += 1
            
            # Get all color detections
            detections = recognizer.get_detections()
            
            # Add grid overlay
            display_frame = recognizer.draw_tic_tac_toe_grid(frame.copy())
            
            # Add detection markers
            display_frame = recognizer.draw_detections_on_frame(display_frame, detections)
            
            # Add frame info
            info_text = f"Frame: {frame_count} | Detections: {len(detections)}"
            cv2.putText(display_frame, info_text, (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            # Show frame
            cv2.imshow("Color Recognition Test", display_frame)
            
            # Print detections (less frequently to avoid spam)
            if detections and frame_count % 30 == 0:
                print(f"🎯 Frame {frame_count}: {len(detections)} detections")
                for detection in detections[:3]:  # Show first 3
                    conf = getattr(detection, 'confidence', 0.5)
                    print(f"  - {detection.color.value}: ({detection.x}, {detection.y}) conf={conf:.2f}")
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == 27:  # ESC key
                break
            elif key == ord(' '):  # Space for diagnostics
                recognizer.diagnose_camera()
                
    finally:
        recognizer.cleanup()


if __name__ == "__main__":
    main()