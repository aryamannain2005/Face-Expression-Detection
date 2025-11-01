#!/usr/bin/env python3
"""
Demo script showing different ways to use the RealTimeExpressionDetector
"""

from expression_detection import RealTimeExpressionDetector
import time

def demo_basic_usage():
    """Demo basic usage with default settings"""
    print("🎬 Demo 1: Basic Usage")
    print("This will run for 10 seconds with default settings...")
    
    detector = RealTimeExpressionDetector()
    
    # Run for 10 seconds
    start_time = time.time()
    while time.time() - start_time < 10:
        ret, frame = detector.cap.read()
        if not ret:
            break
            
        detector.process_frame(frame)
        cv2.imshow('Demo 1: Basic Usage', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    detector.cleanup()

def demo_high_confidence():
    """Demo with high confidence threshold"""
    print("🎬 Demo 2: High Confidence Mode")
    print("This will only show emotions with >70% confidence...")
    
    detector = RealTimeExpressionDetector(confidence_threshold=0.7)
    
    # Run for 10 seconds
    start_time = time.time()
    while time.time() - start_time < 10:
        ret, frame = detector.cap.read()
        if not ret:
            break
            
        detector.process_frame(frame)
        cv2.imshow('Demo 2: High Confidence', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    detector.cleanup()

def demo_long_history():
    """Demo with longer emotion history"""
    print("🎬 Demo 3: Long History Mode")
    print("This will track emotions over 60 frames...")
    
    detector = RealTimeExpressionDetector(history_size=60)
    
    # Run for 10 seconds
    start_time = time.time()
    while time.time() - start_time < 10:
        ret, frame = detector.cap.read()
        if not ret:
            break
            
        detector.process_frame(frame)
        cv2.imshow('Demo 3: Long History', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    detector.cleanup()

def main():
    """Run all demos"""
    print("🎭 Real-Time Expression Detection Demos")
    print("=" * 50)
    
    demos = [
        ("Basic Usage", demo_basic_usage),
        ("High Confidence", demo_high_confidence),
        ("Long History", demo_long_history)
    ]
    
    for i, (name, demo_func) in enumerate(demos, 1):
        print(f"\n{i}. {name}")
        print("Press Enter to start demo (or 'q' to quit)...")
        
        user_input = input().strip().lower()
        if user_input == 'q':
            print("👋 Goodbye!")
            break
        
        try:
            demo_func()
            print(f"✅ Demo {i} completed!")
        except Exception as e:
            print(f"❌ Error in demo {i}: {e}")
        
        # Small pause between demos
        time.sleep(1)
    
    print("\n🎉 All demos completed!")

if __name__ == "__main__":
    import cv2
    main() 