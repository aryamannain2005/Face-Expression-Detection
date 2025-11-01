#!/usr/bin/env python3
"""
Enhanced Real-Time Face Expression Detection
Features: Higher FPS, Better Accuracy, More Interactivity, Advanced UI
"""

import cv2
import numpy as np
from fer import FER
import time
from collections import deque
import argparse
import sys
import threading
from datetime import datetime
import json

class EnhancedExpressionDetector:
    def __init__(self, camera_index=0, history_size=60, confidence_threshold=0.4, 
                 processing_fps=15, enable_smoothing=True):
        """
        Initialize the enhanced expression detector
        
        Args:
            camera_index (int): Index of the camera to use
            history_size (int): Number of frames to keep in emotion history
            confidence_threshold (float): Minimum confidence threshold for emotion detection
            processing_fps (int): Target FPS for processing (affects accuracy vs speed)
            enable_smoothing (bool): Enable temporal smoothing for more stable results
        """
        self.camera_index = camera_index
        self.confidence_threshold = confidence_threshold
        self.processing_fps = processing_fps
        self.enable_smoothing = enable_smoothing
        self.emotion_history = deque(maxlen=history_size)
        self.smoothed_emotions = {}
        self.fps_counter = 0
        self.fps_start_time = time.time()
        self.fps = 0
        self.processing_fps_actual = 0
        self.frame_count = 0
        self.last_processing_time = time.time()
        self.frame_skip_counter = 0
        self.frame_skip_rate = 3  # Process every 3rd frame for smoother display
        self.last_detection_result = None  # Cache last detection result
        
        # Performance tracking
        self.avg_processing_time = 0
        self.processing_times = deque(maxlen=30)
        
        # Interactive features
        self.show_emotion_bars = True
        self.show_history_graph = True
        self.show_fps = True
        self.show_landmarks = False
        self.recording = False
        self.recorded_frames = []
        self.recording_start_time = None
        
        # Statistics
        self.emotion_stats = {
            'happy': 0, 'sad': 0, 'angry': 0, 'fear': 0, 
            'surprise': 0, 'disgust': 0, 'neutral': 0
        }
        self.total_detections = 0
        
        # Initialize FER detector with optimized settings
        try:
            self.detector = FER(mtcnn=True)
            print("✅ Enhanced FER detector initialized successfully")
        except Exception as e:
            print(f"❌ Error initializing FER detector: {e}")
            sys.exit(1)
        
        # Initialize camera with optimized settings
        self.cap = cv2.VideoCapture(camera_index)
        if not self.cap.isOpened():
            print(f"❌ Error: Could not open camera at index {camera_index}")
            sys.exit(1)
        
        # Optimize camera settings for better performance (lower resolution for speed)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 480)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 360)
        self.cap.set(cv2.CAP_PROP_FPS, 30)
        self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Reduce latency
        
        print("✅ Enhanced camera initialized successfully")
        
        # Enhanced emotion colors with gradients
        self.emotion_colors = {
            'angry': (0, 0, 255),      # Red
            'disgust': (0, 165, 255),  # Orange
            'fear': (128, 0, 128),     # Purple
            'happy': (0, 255, 255),    # Yellow
            'sad': (255, 0, 0),        # Blue
            'surprise': (0, 255, 0),   # Green
            'neutral': (255, 255, 255) # White
        }
        
        # Smoothing weights for temporal filtering
        self.smoothing_alpha = 0.7
        
        print(f"🎯 Target Processing FPS: {processing_fps}")
        print(f"📊 Confidence Threshold: {confidence_threshold}")
        print(f"🔄 Smoothing Enabled: {enable_smoothing}")
    
    def calculate_fps(self):
        """Calculate and update FPS"""
        self.fps_counter += 1
        if time.time() - self.fps_start_time >= 1.0:
            self.fps = self.fps_counter
            self.fps_counter = 0
            self.fps_start_time = time.time()
    
    def smooth_emotions(self, emotions):
        """Apply temporal smoothing to emotion predictions"""
        if not self.enable_smoothing:
            return emotions
        
        smoothed = {}
        for emotion, confidence in emotions.items():
            if emotion in self.smoothed_emotions:
                # Exponential moving average
                smoothed[emotion] = (self.smoothing_alpha * confidence + 
                                   (1 - self.smoothing_alpha) * self.smoothed_emotions[emotion])
            else:
                smoothed[emotion] = confidence
        
        self.smoothed_emotions = smoothed
        return smoothed
    
    def get_dominant_emotion(self, emotions):
        """Get the dominant emotion with enhanced confidence check"""
        if not emotions:
            return None, 0
        
        # Apply smoothing if enabled
        if self.enable_smoothing:
            emotions = self.smooth_emotions(emotions)
        
        dominant_emotion = max(emotions, key=emotions.get)
        confidence = emotions[dominant_emotion]
        
        if confidence >= self.confidence_threshold:
            return dominant_emotion, confidence
        return None, 0
    
    def update_statistics(self, dominant_emotion):
        """Update emotion statistics"""
        if dominant_emotion:
            self.emotion_stats[dominant_emotion] += 1
            self.total_detections += 1
    
    def draw_enhanced_emotion_bars(self, frame, emotions, x, y, w, h):
        """Draw enhanced emotion confidence bars with gradients"""
        if not self.show_emotion_bars:
            return
            
        bar_width = 120
        bar_height = 18
        start_x = x + w + 15
        start_y = y
        
        # Sort emotions by confidence
        sorted_emotions = sorted(emotions.items(), key=lambda x: x[1], reverse=True)
        
        # Draw background panel
        panel_width = bar_width + 100
        panel_height = len(sorted_emotions) * 25 + 10
        cv2.rectangle(frame, (start_x - 5, start_y - 5), 
                     (start_x + panel_width, start_y + panel_height), 
                     (0, 0, 0), -1)
        cv2.rectangle(frame, (start_x - 5, start_y - 5), 
                     (start_x + panel_width, start_y + panel_height), 
                     (255, 255, 255), 1)
        
        for i, (emotion, confidence) in enumerate(sorted_emotions):
            if i >= 6:  # Show top 6 emotions
                break
                
            # Draw emotion name with icon
            emotion_icons = {
                'happy': '😊', 'sad': '😢', 'angry': '😠', 
                'fear': '😨', 'surprise': '😲', 'disgust': '🤢', 'neutral': '😐'
            }
            icon = emotion_icons.get(emotion, '')
            label = f"{icon} {emotion}"
            cv2.putText(frame, label, (start_x, start_y + i * 25 + 15), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Draw gradient confidence bar
            bar_length = int(bar_width * confidence)
            color = self.emotion_colors.get(emotion, (255, 255, 255))
            
            # Create gradient effect
            for j in range(bar_length):
                alpha = j / bar_width
                gradient_color = tuple(int(c * alpha) for c in color)
                cv2.line(frame, (start_x + 80 + j, start_y + i * 25), 
                        (start_x + 80 + j, start_y + i * 25 + bar_height), 
                        gradient_color, 1)
            
            # Draw bar outline
            cv2.rectangle(frame, (start_x + 80, start_y + i * 25), 
                         (start_x + 80 + bar_width, start_y + i * 25 + bar_height), 
                         (255, 255, 255), 1)
            
            # Draw confidence percentage
            cv2.putText(frame, f"{confidence:.1%}", 
                       (start_x + 80 + bar_width + 5, start_y + i * 25 + 12), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    
    def draw_enhanced_history_graph(self, frame):
        """Draw enhanced emotion history graph with statistics"""
        if not self.show_history_graph or len(self.emotion_history) < 2:
            return
        
        # Create a larger, more detailed graph
        graph_width = 300
        graph_height = 150
        graph_x = 10
        graph_y = 10
        
        # Draw graph background with gradient
        cv2.rectangle(frame, (graph_x, graph_y), (graph_x + graph_width, graph_y + graph_height), 
                     (0, 0, 0), -1)
        cv2.rectangle(frame, (graph_x, graph_y), (graph_x + graph_width, graph_y + graph_height), 
                     (255, 255, 255), 2)
        
        # Draw grid lines
        for i in range(1, 5):
            y_pos = graph_y + (i * graph_height // 5)
            cv2.line(frame, (graph_x, y_pos), (graph_x + graph_width, y_pos), 
                    (50, 50, 50), 1)
        
        # Draw emotion history line with color coding
        points = []
        colors = []
        for i, emotion_data in enumerate(self.emotion_history):
            if emotion_data:
                emotion, confidence = emotion_data
                x = graph_x + int((i / len(self.emotion_history)) * graph_width)
                y = graph_y + graph_height - int(confidence * graph_height)
                points.append((x, y))
                colors.append(self.emotion_colors.get(emotion, (255, 255, 255)))
        
        if len(points) > 1:
            for i in range(len(points) - 1):
                cv2.line(frame, points[i], points[i + 1], colors[i], 3)
        
        # Draw statistics
        if self.total_detections > 0:
            stats_text = f"Total: {self.total_detections}"
            cv2.putText(frame, stats_text, (graph_x + 5, graph_y + graph_height + 20), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    
    def draw_performance_info(self, frame):
        """Draw performance and system information"""
        if not self.show_fps:
            return
            
        # Performance panel
        panel_x = frame.shape[1] - 200
        panel_y = 10
        panel_width = 190
        panel_height = 120
        
        cv2.rectangle(frame, (panel_x, panel_y), (panel_x + panel_width, panel_y + panel_height), 
                     (0, 0, 0), -1)
        cv2.rectangle(frame, (panel_x, panel_y), (panel_x + panel_width, panel_y + panel_height), 
                     (255, 255, 255), 1)
        
        # FPS and performance info
        cv2.putText(frame, f"Display FPS: {self.fps}", (panel_x + 5, panel_y + 20), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 0), 1)
        cv2.putText(frame, f"Processing FPS: {self.processing_fps_actual:.1f}", 
                   (panel_x + 5, panel_y + 35), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 0), 1)
        cv2.putText(frame, f"Avg Process: {self.avg_processing_time:.1f}ms", 
                   (panel_x + 5, panel_y + 50), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 0), 1)
        
        # Recording status
        if self.recording:
            elapsed = time.time() - self.recording_start_time
            cv2.putText(frame, f"Recording: {elapsed:.1f}s", (panel_x + 5, panel_y + 65), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1)
        
        # Settings info
        cv2.putText(frame, f"Confidence: {self.confidence_threshold}", 
                   (panel_x + 5, panel_y + 80), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(frame, f"Smoothing: {'ON' if self.enable_smoothing else 'OFF'}", 
                   (panel_x + 5, panel_y + 95), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    
    def draw_controls_help(self, frame):
        """Draw interactive controls help"""
        help_text = [
            "Controls:",
            "Q - Quit | S - Save Frame | R - Toggle Recording",
            "B - Toggle Bars | H - Toggle History | F - Toggle FPS",
            "L - Toggle Landmarks | +/- - Adjust Confidence"
        ]
        
        y_start = frame.shape[0] - 80
        for i, text in enumerate(help_text):
            cv2.putText(frame, text, (10, y_start + i * 15), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    
    def process_frame_optimized(self, frame):
        """Process a single frame with optimized performance"""
        start_time = time.time()
        result = []
        should_process = False
        
        # Check if we should process this frame
        self.frame_skip_counter += 1
        if self.frame_skip_counter >= self.frame_skip_rate:
            self.frame_skip_counter = 0
            should_process = True
        
        # Check FPS throttling
        current_time = time.time()
        if current_time - self.last_processing_time < (1.0 / self.processing_fps):
            should_process = False
        
        # Process frame or use cached result
        if should_process:
            self.last_processing_time = current_time
            
            try:
                # Resize frame for faster processing (process smaller, display original size)
                if frame.shape[1] > 480:
                    scale_factor = 480 / frame.shape[1]
                    small_frame = cv2.resize(frame, (480, int(frame.shape[0] * scale_factor)))
                    scale_x = frame.shape[1] / small_frame.shape[1]
                    scale_y = frame.shape[0] / small_frame.shape[0]
                else:
                    small_frame = frame
                    scale_x = scale_y = 1.0
                
                # Detect emotions on smaller frame
                result = self.detector.detect_emotions(small_frame)
                
                # Scale results back to original frame size if needed
                if scale_x != 1.0 or scale_y != 1.0:
                    for face in result:
                        face['box'] = [
                            int(face['box'][0] * scale_x),
                            int(face['box'][1] * scale_y),
                            int(face['box'][2] * scale_x),
                            int(face['box'][3] * scale_y)
                        ]
                
                # Cache the result for skipped frames
                self.last_detection_result = result
                
            except Exception as e:
                print(f"Error processing frame: {e}")
                # Use cached result if available on error
                if self.last_detection_result:
                    result = self.last_detection_result
        else:
            # Use cached result for this frame
            if self.last_detection_result:
                result = self.last_detection_result
        
        try:
            
            # Process each detected face
            for face in result:
                # Get face coordinates
                x, y, w, h = face['box']
                
                # Get emotions and dominant emotion
                emotions = face['emotions']
                dominant_emotion, confidence = self.get_dominant_emotion(emotions)
                
                # Update statistics
                self.update_statistics(dominant_emotion)
                
                # Add to history
                if dominant_emotion:
                    self.emotion_history.append((dominant_emotion, confidence))
                
                # Draw face rectangle (simplified for better performance)
                color = self.emotion_colors.get(dominant_emotion, (0, 255, 0)) if dominant_emotion else (0, 255, 0)
                cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
                
                # Display enhanced emotion label
                if dominant_emotion:
                    emotion_icons = {
                        'happy': '😊', 'sad': '😢', 'angry': '😠', 
                        'fear': '😨', 'surprise': '😲', 'disgust': '🤢', 'neutral': '😐'
                    }
                    icon = emotion_icons.get(dominant_emotion, '')
                    label = f"{icon} {dominant_emotion}: {confidence:.1%}"
                    
                    # Draw label background
                    (text_width, text_height), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)
                    cv2.rectangle(frame, (x, y - text_height - 10), (x + text_width + 10, y), 
                                 (0, 0, 0), -1)
                    cv2.putText(frame, label, (x + 5, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
                
                # Draw enhanced emotion bars
                self.draw_enhanced_emotion_bars(frame, emotions, x, y, w, h)
            
            # Draw enhanced history graph
            self.draw_enhanced_history_graph(frame)
            
            # Draw performance info
            self.draw_performance_info(frame)
            
            # Draw controls help
            self.draw_controls_help(frame)
            
            # Update processing time tracking
            if should_process:
                processing_time = (time.time() - start_time) * 1000
                self.processing_times.append(processing_time)
                self.avg_processing_time = np.mean(self.processing_times)
                self.processing_fps_actual = 1000 / self.avg_processing_time if self.avg_processing_time > 0 else 0
            
        except Exception as e:
            print(f"Error drawing frame: {e}")
        
        return frame
    
    def handle_key_press(self, key):
        """Handle interactive key presses"""
        if key == ord('q'):
            return False  # Quit
        elif key == ord('s'):
            # Save current frame
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"expression_capture_{timestamp}.jpg"
            cv2.imwrite(filename, self.current_frame)
            print(f"📸 Frame saved as {filename}")
        elif key == ord('r'):
            # Toggle recording
            self.recording = not self.recording
            if self.recording:
                self.recording_start_time = time.time()
                self.recorded_frames = []
                print("🔴 Recording started")
            else:
                print("⏹️ Recording stopped")
        elif key == ord('b'):
            # Toggle emotion bars
            self.show_emotion_bars = not self.show_emotion_bars
            print(f"📊 Emotion bars: {'ON' if self.show_emotion_bars else 'OFF'}")
        elif key == ord('h'):
            # Toggle history graph
            self.show_history_graph = not self.show_history_graph
            print(f"📈 History graph: {'ON' if self.show_history_graph else 'OFF'}")
        elif key == ord('f'):
            # Toggle FPS display
            self.show_fps = not self.show_fps
            print(f"📊 FPS display: {'ON' if self.show_fps else 'OFF'}")
        elif key == ord('l'):
            # Toggle landmarks
            self.show_landmarks = not self.show_landmarks
            print(f"📍 Landmarks: {'ON' if self.show_landmarks else 'OFF'}")
        elif key == ord('+') or key == ord('='):
            # Increase confidence threshold
            self.confidence_threshold = min(0.9, self.confidence_threshold + 0.05)
            print(f"🎯 Confidence threshold: {self.confidence_threshold:.2f}")
        elif key == ord('-'):
            # Decrease confidence threshold
            self.confidence_threshold = max(0.1, self.confidence_threshold - 0.05)
            print(f"🎯 Confidence threshold: {self.confidence_threshold:.2f}")
        
        return True  # Continue
    
    def run(self):
        """Enhanced main loop for real-time emotion detection"""
        print("🚀 Starting enhanced real-time expression detection...")
        print("📋 Interactive Controls:")
        print("  Q - Quit | S - Save Frame | R - Toggle Recording")
        print("  B - Toggle Bars | H - Toggle History | F - Toggle FPS")
        print("  L - Toggle Landmarks | +/- - Adjust Confidence")
        print("=" * 60)
        
        while True:
            # Capture frame
            ret, frame = self.cap.read()
            if not ret:
                print("❌ Failed to grab frame")
                break
            
            # Flip frame horizontally to fix mirror image
            frame = cv2.flip(frame, 1)
            
            self.current_frame = frame.copy()
            
            # Process frame
            processed_frame = self.process_frame_optimized(frame)
            
            # Calculate FPS
            self.calculate_fps()
            
            # Show frame (use shorter waitKey for faster display)
            cv2.imshow('Enhanced Real-Time Expression Detection', processed_frame)
            
            # Handle key presses (shorter wait for more responsive display)
            key = cv2.waitKey(1) & 0xFF
            if not self.handle_key_press(key):
                break
            
            self.frame_count += 1
        
        # Cleanup
        self.cleanup()
    
    def cleanup(self):
        """Enhanced cleanup with statistics"""
        self.cap.release()
        cv2.destroyAllWindows()
        
        # Print final statistics
        print("\n📊 Final Statistics:")
        print(f"Total frames processed: {self.frame_count}")
        print(f"Average FPS: {self.fps}")
        print(f"Average processing time: {self.avg_processing_time:.1f}ms")
        
        if self.total_detections > 0:
            print("\n🎭 Emotion Distribution:")
            for emotion, count in self.emotion_stats.items():
                percentage = (count / self.total_detections) * 100
                print(f"  {emotion}: {count} ({percentage:.1f}%)")
        
        print("✅ Enhanced cleanup completed")

def main():
    """Main function with enhanced command line argument parsing"""
    parser = argparse.ArgumentParser(description='Enhanced Real-time Face Expression Detection')
    parser.add_argument('--camera', type=int, default=0, help='Camera index (default: 0)')
    parser.add_argument('--confidence', type=float, default=0.4, help='Confidence threshold (default: 0.4)')
    parser.add_argument('--history', type=int, default=60, help='Emotion history size (default: 60)')
    parser.add_argument('--fps', type=int, default=15, help='Target processing FPS (default: 15 for smoother display)')
    parser.add_argument('--no-smoothing', action='store_true', help='Disable temporal smoothing')
    
    args = parser.parse_args()
    
    try:
        detector = EnhancedExpressionDetector(
            camera_index=args.camera,
            confidence_threshold=args.confidence,
            history_size=args.history,
            processing_fps=args.fps,
            enable_smoothing=not args.no_smoothing
        )
        detector.run()
    except KeyboardInterrupt:
        print("\n👋 Interrupted by user")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main() 