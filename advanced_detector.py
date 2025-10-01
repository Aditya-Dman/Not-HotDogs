"""
Advanced Not Hot Dogs Detector with Food-Specific Model
"""

import torch
from transformers import AutoImageProcessor, AutoModelForImageClassification
from PIL import Image
import requests
import numpy as np
import argparse
import os
import sys
from typing import Tuple, Dict


class AdvancedNotHotDogsDetector:
    """
    A more advanced detector using a food-specific model.
    """
    
    def __init__(self):
        """Initialize with a food-specific model."""
        print("🌭 Loading Advanced Not Hot Dogs detector...")
        print("Using food-specific model: nateraw/food")
        
        try:
            self.processor = AutoImageProcessor.from_pretrained("nateraw/food")
            self.model = AutoModelForImageClassification.from_pretrained("nateraw/food")
            print("✅ Food model loaded successfully!")
        except Exception as e:
            print(f"❌ Error loading food model: {e}")
            print("🔄 Falling back to general vision model...")
            try:
                self.processor = AutoImageProcessor.from_pretrained("google/vit-base-patch16-224")
                self.model = AutoModelForImageClassification.from_pretrained("google/vit-base-patch16-224")
                print("✅ Fallback model loaded successfully!")
            except Exception as e2:
                print(f"❌ Error loading fallback model: {e2}")
                sys.exit(1)
                
        # Hot dog related keywords to look for in model predictions
        self.hotdog_keywords = [
            'hot dog', 'hotdog', 'frankfurter', 'wiener', 'sausage',
            'bratwurst', 'corn dog', 'chili dog', 'hot_dog'
        ]
    
    def load_image(self, image_path: str) -> Image.Image:
        """Load an image from file path or URL."""
        try:
            if image_path.startswith(('http://', 'https://')):
                # Add headers to avoid 403 errors
                headers = {
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
                }
                response = requests.get(image_path, headers=headers, stream=True)
                response.raise_for_status()
                image = Image.open(response.raw)
            else:
                if not os.path.exists(image_path):
                    raise FileNotFoundError(f"Image file not found: {image_path}")
                image = Image.open(image_path)
            
            if image.mode != 'RGB':
                image = image.convert('RGB')
                
            return image
            
        except Exception as e:
            print(f"❌ Error loading image: {e}")
            return None
    
    def predict(self, image_path: str) -> Tuple[str, float, Dict]:
        """Predict if an image contains a hot dog or not."""
        image = self.load_image(image_path)
        if image is None:
            return "Error", 0.0, {}
        
        print(f"🔍 Analyzing image: {os.path.basename(image_path) if not image_path.startswith('http') else 'URL'}")
        
        # Preprocess the image
        inputs = self.processor(image, return_tensors="pt")
        
        # Make prediction
        with torch.no_grad():
            outputs = self.model(**inputs)
            probabilities = torch.nn.functional.softmax(outputs.logits[0], dim=-1)
        
        # Get top 10 predictions for better hot dog detection
        top_predictions = {}
        top_indices = torch.topk(probabilities, min(10, len(probabilities))).indices
        
        for i, idx in enumerate(top_indices):
            label = self.model.config.id2label[idx.item()]
            confidence = probabilities[idx.item()].item()
            top_predictions[label] = confidence
        
        # Check for hot dogs with more sophisticated matching
        is_hotdog = False
        hotdog_confidence = 0.0
        matched_label = ""
        
        for label, confidence in top_predictions.items():
            label_lower = label.lower().replace('_', ' ').replace('-', ' ')
            
            # Direct keyword matching
            for keyword in self.hotdog_keywords:
                if keyword in label_lower:
                    is_hotdog = True
                    if confidence > hotdog_confidence:
                        hotdog_confidence = confidence
                        matched_label = label
                    break
            
            if is_hotdog and confidence > hotdog_confidence:
                hotdog_confidence = confidence
                matched_label = label
        
        # Silicon Valley style response
        if is_hotdog:
            prediction = f"🌭 HOT DOG! (detected: {matched_label})"
        else:
            prediction = "❌ NOT HOT DOG"
            hotdog_confidence = max(top_predictions.values())
            
        return prediction, hotdog_confidence, dict(list(top_predictions.items())[:5])
    
    def print_results(self, prediction: str, confidence: float, top_predictions: Dict, image_path: str):
        """Print the results in a nice format."""
        print("\n" + "="*60)
        print(f"🖼️  IMAGE: {os.path.basename(image_path) if not image_path.startswith('http') else 'URL'}")
        print("="*60)
        print(f"🎯 RESULT: {prediction}")
        print(f"📊 CONFIDENCE: {confidence:.2%}")
        print("\n📋 TOP PREDICTIONS:")
        
        for i, (label, conf) in enumerate(top_predictions.items(), 1):
            # Check if this label contains hot dog keywords
            label_lower = label.lower().replace('_', ' ').replace('-', ' ')
            is_hotdog_label = any(kw in label_lower for kw in self.hotdog_keywords)
            icon = "🌭" if is_hotdog_label else "🍽️"
            print(f"  {i}. {icon} {label}: {conf:.2%}")
        
        print("="*60)


def main():
    """Main function to run the advanced hot dog detector."""
    parser = argparse.ArgumentParser(
        description="🌭 Advanced Not Hot Dogs Detector with Food-Specific AI!",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python advanced_detector.py image.jpg
  python advanced_detector.py sample_images/*.jpg
        """
    )
    
    parser.add_argument(
        'images',
        nargs='+',
        help='Path to image file(s) or URL(s) to analyze'
    )
    
    args = parser.parse_args()
    
    # Initialize detector
    detector = AdvancedNotHotDogsDetector()
    
    print(f"\n🚀 Starting analysis of {len(args.images)} image(s)...")
    
    # Process each image
    for image_path in args.images:
        try:
            prediction, confidence, top_predictions = detector.predict(image_path)
            detector.print_results(prediction, confidence, top_predictions, image_path)
            
        except Exception as e:
            print(f"❌ Error processing {image_path}: {e}")
        
        if len(args.images) > 1:
            print("\n" + "-"*60 + "\n")
    
    print("🎉 Analysis complete! Thanks for using Advanced Not Hot Dogs Detector!")


if __name__ == "__main__":
    main()