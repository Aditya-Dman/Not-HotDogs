"""
Not Hot Dogs Detector - AI-Powered by Aditya Dhiman!
Using Hugging Face transformers for image classification

This script uses a pre-trained image classification model to determine
if an image contains a hot dog or not. Built by Aditya Dhiman with modern AI.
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


class NotHotDogsDetector:
    """
    A detector that classifies images as hot dogs or not hot dogs.
    """
    
    def __init__(self, model_name: str = "google/vit-base-patch16-224"):
        """
        Initialize the detector with a pre-trained vision transformer model.
        
        Args:
            model_name: HuggingFace model identifier
        """
        print("[HOT DOG DETECTOR] Loading the Not Hot Dogs detector...")
        print(f"Using model: {model_name}")
        
        try:
            self.processor = AutoImageProcessor.from_pretrained(model_name)
            self.model = AutoModelForImageClassification.from_pretrained(model_name)
            print("[SUCCESS] Model loaded successfully!")
        except Exception as e:
            print(f"[ERROR] Error loading model: {e}")
            sys.exit(1)
            
        # Hot dog related keywords to look for in model predictions
        self.hotdog_keywords = [
            'hot dog', 'hotdog', 'frankfurter', 'wiener', 'sausage',
            'bratwurst', 'corn dog', 'chili dog'
        ]
    
    def load_image(self, image_path: str) -> Image.Image:
        """
        Load an image from file path or URL.
        
        Args:
            image_path: Path to local image file or URL
            
        Returns:
            PIL Image object
        """
        try:
            if image_path.startswith(('http://', 'https://')):
                # Load from URL
                response = requests.get(image_path, stream=True)
                response.raise_for_status()
                image = Image.open(response.raw)
            else:
                # Load from local file
                if not os.path.exists(image_path):
                    raise FileNotFoundError(f"Image file not found: {image_path}")
                image = Image.open(image_path)
            
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
                
            return image
            
        except Exception as e:
            print(f"[ERROR] Error loading image: {e}")
            return None
    
    def predict(self, image_path: str) -> Tuple[str, float, Dict]:
        """
        Predict if an image contains a hot dog or not.
        
        Args:
            image_path: Path to image file or URL
            
        Returns:
            Tuple of (prediction, confidence, top_predictions)
        """
        # Load the image
        image = self.load_image(image_path)
        if image is None:
            return "Error", 0.0, {}
        
        print(f"[ANALYZING] Analyzing image: {os.path.basename(image_path) if not image_path.startswith('http') else 'URL'}")
        
        # Preprocess the image
        inputs = self.processor(image, return_tensors="pt")
        
        # Make prediction
        with torch.no_grad():
            outputs = self.model(**inputs)
            probabilities = torch.nn.functional.softmax(outputs.logits[0], dim=-1)
        
        # Get top 5 predictions
        top_predictions = {}
        top_indices = torch.topk(probabilities, 5).indices
        
        for i, idx in enumerate(top_indices):
            label = self.model.config.id2label[idx.item()]
            confidence = probabilities[idx.item()].item()
            top_predictions[label] = confidence
        
        # Check if any prediction contains hot dog keywords
        is_hotdog = False
        hotdog_confidence = 0.0
        
        for label, confidence in top_predictions.items():
            label_lower = label.lower()
            if any(keyword in label_lower for keyword in self.hotdog_keywords):
                is_hotdog = True
                hotdog_confidence = max(hotdog_confidence, confidence)
                break
        
        # Silicon Valley style response
        if is_hotdog:
            prediction = "[HOT DOG!] This is a hot dog!"
        else:
            prediction = "[NOT HOT DOG] This is not a hot dog"
            
        return prediction, hotdog_confidence if is_hotdog else max(top_predictions.values()), top_predictions
    
    def print_results(self, prediction: str, confidence: float, top_predictions: Dict, image_path: str):
        """
        Print the results in a nice format.
        """
        print("\n" + "="*50)
        print(f"IMAGE: {os.path.basename(image_path) if not image_path.startswith('http') else 'URL'}")
        print("="*50)
        print(f"RESULT: {prediction}")
        print(f"CONFIDENCE: {confidence:.2%}")
        print("\nTOP PREDICTIONS:")
        
        for i, (label, conf) in enumerate(top_predictions.items(), 1):
            icon = "[HOT DOG]" if any(kw in label.lower() for kw in self.hotdog_keywords) else "[FOOD]"
            print(f"  {i}. {icon} {label}: {conf:.2%}")
        
        print("="*50)


def main():
    """
    Main function to run the hot dog detector from command line.
    """
    parser = argparse.ArgumentParser(
        description="🌭 Not Hot Dogs Detector - Silicon Valley Style!",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python hotdog_detector.py image.jpg
  python hotdog_detector.py https://example.com/hotdog.jpg
  python hotdog_detector.py sample_images/hotdog1.jpg sample_images/pizza.jpg
        """
    )
    
    parser.add_argument(
        'images',
        nargs='+',
        help='Path to image file(s) or URL(s) to analyze'
    )
    
    parser.add_argument(
        '--model',
        default='google/vit-base-patch16-224',
        help='HuggingFace model to use (default: google/vit-base-patch16-224)'
    )
    
    args = parser.parse_args()
    
    # Initialize detector
    detector = NotHotDogsDetector(model_name=args.model)
    
    print(f"\n[STARTING] Starting analysis of {len(args.images)} image(s)...")
    
    # Process each image
    for image_path in args.images:
        try:
            prediction, confidence, top_predictions = detector.predict(image_path)
            detector.print_results(prediction, confidence, top_predictions, image_path)
            
        except Exception as e:
            print(f"[ERROR] Error processing {image_path}: {e}")
        
        if len(args.images) > 1:
            print("\n" + "-"*50 + "\n")
    
    print("[COMPLETE] Analysis complete! Thanks for using Not Hot Dogs Detector!")


if __name__ == "__main__":
    main()