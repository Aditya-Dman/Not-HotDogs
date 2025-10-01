"""
Batch processor for the Not Hot Dogs detector
"""

import os
from hotdog_detector import NotHotDogsDetector
import json
from datetime import datetime


def batch_process(image_directory: str, output_file: str = None):
    """
    Process all images in a directory and save results.
    
    Args:
        image_directory: Directory containing images to process
        output_file: Optional JSON file to save results
    """
    detector = NotHotDogsDetector()
    
    # Get all image files
    image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff'}
    image_files = []
    
    for file in os.listdir(image_directory):
        if os.path.splitext(file)[1].lower() in image_extensions:
            image_files.append(os.path.join(image_directory, file))
    
    if not image_files:
        print(f"❌ No image files found in {image_directory}")
        return
    
    print(f"🔍 Found {len(image_files)} images to process...")
    
    results = []
    
    for image_path in image_files:
        prediction, confidence, top_predictions = detector.predict(image_path)
        
        result = {
            'image': os.path.basename(image_path),
            'path': image_path,
            'prediction': prediction,
            'confidence': confidence,
            'top_predictions': top_predictions,
            'timestamp': datetime.now().isoformat()
        }
        
        results.append(result)
        detector.print_results(prediction, confidence, top_predictions, image_path)
        print("\n" + "-"*50 + "\n")
    
    # Save results if output file specified
    if output_file:
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"💾 Results saved to {output_file}")
    
    # Summary
    hotdogs = sum(1 for r in results if "HOT DOG" in r['prediction'])
    not_hotdogs = len(results) - hotdogs
    
    print("📊 SUMMARY:")
    print(f"   🌭 Hot Dogs: {hotdogs}")
    print(f"   ❌ Not Hot Dogs: {not_hotdogs}")
    print(f"   📈 Hot Dog Ratio: {hotdogs/len(results):.1%}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Batch process images with Not Hot Dogs detector")
    parser.add_argument('directory', help='Directory containing images to process')
    parser.add_argument('--output', '-o', help='JSON file to save results')
    
    args = parser.parse_args()
    
    if not os.path.isdir(args.directory):
        print(f"❌ Directory not found: {args.directory}")
        exit(1)
    
    batch_process(args.directory, args.output)