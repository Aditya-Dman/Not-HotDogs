"""
Create a simple test image for the hot dog detector
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_test_image():
    """Create a simple test image with text."""
    # Create a simple image
    width, height = 400, 300
    image = Image.new('RGB', (width, height), color='lightblue')
    
    # Add text
    draw = ImageDraw.Draw(image)
    
    # Try to use a default font, fallback if not available
    try:
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        font = ImageFont.load_default()
    
    text = "🌭 TEST IMAGE 🌭"
    
    # Calculate text position to center it
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = (width - text_width) // 2
    y = (height - text_height) // 2
    
    draw.text((x, y), text, fill='darkblue', font=font)
    
    # Add some simple shapes to make it look like food
    draw.ellipse([150, 200, 250, 250], fill='orange', outline='red', width=3)
    
    return image

if __name__ == "__main__":
    # Create sample images directory if it doesn't exist
    os.makedirs('sample_images', exist_ok=True)
    
    # Create and save test image
    test_image = create_test_image()
    test_image.save('sample_images/test_image.jpg')
    
    print("✅ Created test image: sample_images/test_image.jpg")
    print("🚀 You can now test with: python hotdog_detector.py sample_images/test_image.jpg")