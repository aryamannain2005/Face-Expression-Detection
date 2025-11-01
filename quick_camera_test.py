#!/usr/bin/env python3
"""
Quick camera test to find Mac's built-in camera
"""

import cv2
import time

def test_camera_quick(camera_index):
    """Quick test of a camera index"""
    print(f"Testing camera {camera_index}...")
    
    cap = cv2.VideoCapture(camera_index)
    if not cap.isOpened():
        print(f"  ❌ Camera {camera_index} not available")
        return False
    
    # Try to capture a frame
    ret, frame = cap.read()
    if not ret:
        print(f"  ❌ Camera {camera_index} failed to capture")
        cap.release()
        return False
    
    print(f"  ✅ Camera {camera_index} working - Size: {frame.shape}")
    
    # Show frame briefly
    cv2.putText(frame, f"Camera {camera_index}", (10, 30), 
               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow(f'Camera {camera_index}', frame)
    cv2.waitKey(2000)  # Show for 2 seconds
    cv2.destroyAllWindows()
    
    cap.release()
    return True

def main():
    print("🔍 Quick Camera Test")
    print("=" * 30)
    print("Testing cameras 0-3...")
    print("Look for your Mac's built-in camera (not phone camera)")
    print("The phone camera usually shows a different angle/view\n")
    
    working_cameras = []
    
    for i in range(4):
        if test_camera_quick(i):
            working_cameras.append(i)
    
    print(f"\n📊 Results:")
    print(f"Working cameras: {working_cameras}")
    
    if working_cameras:
        print(f"\n🎯 Try these commands:")
        for cam in working_cameras:
            print(f"  python3 expression_detection.py --camera {cam}")
        
        print(f"\n💡 Tip: Camera 0 is usually the default (phone),")
        print(f"   Camera 1 is often the Mac's built-in camera.")
    else:
        print("❌ No cameras found!")

if __name__ == "__main__":
    main() 