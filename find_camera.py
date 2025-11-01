#!/usr/bin/env python3
"""
Script to find and test different camera indices
"""

import cv2
import time

def test_camera(camera_index):
    """Test a specific camera index"""
    print(f"\n🔍 Testing camera index {camera_index}...")
    
    cap = cv2.VideoCapture(camera_index)
    if not cap.isOpened():
        print(f"❌ Camera {camera_index} not available")
        return False
    
    # Set camera properties
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    # Try to capture a frame
    ret, frame = cap.read()
    if not ret:
        print(f"❌ Camera {camera_index} failed to capture frame")
        cap.release()
        return False
    
    print(f"✅ Camera {camera_index} working - Frame size: {frame.shape}")
    
    # Show the frame for 3 seconds
    start_time = time.time()
    while time.time() - start_time < 3:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Add camera index text to frame
        cv2.putText(frame, f"Camera {camera_index}", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(frame, "Press 'q' to skip", (10, 70), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        cv2.imshow(f'Camera {camera_index} Test', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    return True

def main():
    """Test multiple camera indices"""
    print("📹 Camera Detection Tool")
    print("=" * 40)
    print("This will test different camera indices to find your Mac's built-in camera.")
    print("Look for the camera that shows your Mac's camera view (not phone).")
    print("Press 'q' to skip any camera test.\n")
    
    # Test common camera indices
    camera_indices = [0, 1, 2, 3]
    
    for camera_index in camera_indices:
        print(f"\nTesting camera {camera_index}...")
        user_input = input("Press Enter to test this camera (or 's' to skip): ").strip().lower()
        
        if user_input == 's':
            print("Skipping camera", camera_index)
            continue
        
        if test_camera(camera_index):
            print(f"\n🎯 Camera {camera_index} is working!")
            print("Is this your Mac's built-in camera? (y/n): ", end="")
            user_choice = input().strip().lower()
            
            if user_choice == 'y':
                print(f"\n✅ Found your Mac's camera at index {camera_index}")
                print(f"Use this command to run expression detection:")
                print(f"python3 expression_detection.py --camera {camera_index}")
                break
        else:
            print(f"Camera {camera_index} is not available or not working.")
    
    print("\n🎉 Camera detection complete!")

if __name__ == "__main__":
    main() 