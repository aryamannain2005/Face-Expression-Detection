#!/usr/bin/env python3
"""
Test script to verify installation and basic functionality
"""

import sys
import cv2
import numpy as np

def test_opencv():
    """Test OpenCV installation"""
    print("Testing OpenCV...")
    try:
        # Test basic OpenCV functionality
        img = np.zeros((100, 100, 3), dtype=np.uint8)
        cv2.rectangle(img, (10, 10), (90, 90), (0, 255, 0), 2)
        print("✅ OpenCV working correctly")
        return True
    except Exception as e:
        print(f"❌ OpenCV error: {e}")
        return False

def test_camera():
    """Test camera access"""
    print("Testing camera access...")
    try:
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("❌ Could not open camera")
            return False
        
        ret, frame = cap.read()
        cap.release()
        
        if ret and frame is not None:
            print(f"✅ Camera working - Frame size: {frame.shape}")
            return True
        else:
            print("❌ Could not capture frame from camera")
            return False
    except Exception as e:
        print(f"❌ Camera error: {e}")
        return False

def test_fer():
    """Test FER (Facial Emotion Recognition) installation"""
    print("Testing FER installation...")
    try:
        from fer import FER
        detector = FER(mtcnn=True)
        print("✅ FER installed and initialized successfully")
        return True
    except ImportError as e:
        print(f"❌ FER not installed: {e}")
        print("Please install FER: pip install fer")
        return False
    except Exception as e:
        print(f"❌ FER error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Running installation tests...\n")
    
    tests = [
        ("OpenCV", test_opencv),
        ("Camera", test_camera),
        ("FER", test_fer)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"Testing {test_name}...")
        if test_func():
            passed += 1
        print()
    
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your system is ready for real-time expression detection.")
        print("Run: python expression_detection.py")
    else:
        print("⚠️  Some tests failed. Please check the errors above and install missing dependencies.")
        print("Run: pip install -r requirements.txt")

if __name__ == "__main__":
    main() 