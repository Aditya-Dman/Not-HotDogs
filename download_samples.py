"""
Download sample test images for the Not Hot Dogs detector
"""

import requests
import os
from PIL import Image
import io

def download_image(url, filename):
    """Download an image from URL and save it."""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # Open and save the image
        image = Image.open(io.BytesIO(response.content))
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        image.save(f'sample_images/{filename}')
        print(f"✅ Downloaded: {filename}")
        return True
        
    except Exception as e:
        print(f"❌ Failed to download {filename}: {e}")
        return False

def main():
    """Download sample images for testing."""
    print("🌭 Downloading sample images for testing...")
    
    # Create sample_images directory if it doesn't exist
    os.makedirs('sample_images', exist_ok=True)
    
    # Sample images with direct URLs (these are placeholder - you'll need real URLs)
    test_images = [
        # Hot dogs (you'll need to find actual URLs)
        # ("https://example.com/hotdog1.jpg", "hotdog_classic.jpg"),
        # ("https://example.com/hotdog2.jpg", "corn_dog.jpg"),
        
        # Non-hot dogs
        # ("https://example.com/pizza.jpg", "pizza_slice.jpg"),
        # ("https://example.com/burger.jpg", "hamburger.jpg"),
    ]
    
    if not test_images:
        print("\n📝 To add test images:")
        print("1. Find images online (Unsplash, Pixabay, etc.)")
        print("2. Right-click → 'Copy image address'")
        print("3. Add URLs to this script")
        print("4. Or manually save images to sample_images/ folder")
        print("\n🎯 Recommended searches:")
        print("   - 'hot dog food' (for hot dogs)")
        print("   - 'hamburger' (for not hot dogs)")
        print("   - 'pizza slice' (for not hot dogs)")
        print("   - 'sandwich' (for not hot dogs)")
        
    print("\n🚀 You can also test directly with URLs:")
    print("python hotdog_detector.py \"https://your-image-url.jpg\"")

if __name__ == "__main__":
    main()