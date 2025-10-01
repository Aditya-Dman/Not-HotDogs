"""
Quick setup and test script for the Not Hot Dogs detector
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and print the result."""
    print(f"\n🔧 {description}...")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {description} completed successfully!")
            if result.stdout.strip():
                print(result.stdout)
        else:
            print(f"❌ {description} failed:")
            print(result.stderr)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error during {description}: {e}")
        return False

def main():
    """Quick setup and test."""
    print("🌭 Not Hot Dogs Detector - Quick Setup & Test")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists('hotdog_detector.py'):
        print("❌ Please run this script from the Not-HotDogs directory")
        return
    
    # Create test image if it doesn't exist
    if not os.path.exists('sample_images/test_image.jpg'):
        print("📸 Creating test image...")
        run_command('python create_test_image.py', 'Test image creation')
    
    # Test the basic detector
    print("\n🚀 Testing basic detector...")
    run_command('python hotdog_detector.py sample_images/test_image.jpg', 'Basic detector test')
    
    # Try advanced detector if available
    print("\n🔬 Testing advanced detector...")
    success = run_command('python advanced_detector.py sample_images/test_image.jpg', 'Advanced detector test')
    
    print("\n" + "=" * 50)
    print("🎯 SETUP COMPLETE!")
    print("\n📋 What you can do now:")
    print("1. Add real images to sample_images/ directory")
    print("2. Test with: python hotdog_detector.py your_image.jpg")
    print("3. Batch process: python batch_processor.py sample_images/")
    print("4. Try advanced model: python advanced_detector.py your_image.jpg")
    print("\n🌭 Happy hot dog detecting!")
    print("Created by Aditya Dhiman 🚀")

if __name__ == "__main__":
    main()