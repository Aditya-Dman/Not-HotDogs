"""
🌭 Live Hot Dog Detection using Webcam
Real-time detection with OpenCV camera feed
"""

import cv2
import numpy as np
from PIL import Image
import torch
from transformers import AutoImageProcessor, AutoModelForImageClassification
import time

class LiveHotDogDetector:
    """Real-time hot dog detector using webcam."""
    
    def __init__(self):
        """Initialize the live detector."""
        print("🌭 Starting Live Hot Dog Detector...")
        print("Loading AI model...")
        
        try:
            self.processor = AutoImageProcessor.from_pretrained("google/vit-base-patch16-224")
            self.model = AutoModelForImageClassification.from_pretrained("google/vit-base-patch16-224")
            print("✅ Model loaded successfully!")
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            raise
            
        self.hotdog_keywords = [
            'hot dog', 'hotdog', 'frankfurter', 'wiener', 'sausage',
            'bratwurst', 'corn dog', 'chili dog'
        ]
        
        # Detection state
        self.last_detection_time = 0
        self.detection_interval = 1.0  # Detect every 1 second
        self.current_prediction = "Initializing..."
        self.current_confidence = 0.0
        self.is_hotdog = False
    
    def predict_frame(self, frame):
        """Predict hot dog in a single frame."""
        try:
            # Convert BGR to RGB
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_image = Image.fromarray(rgb_frame)
            
            # Preprocess
            inputs = self.processor(pil_image, return_tensors="pt")
            
            # Predict
            with torch.no_grad():
                outputs = self.model(**inputs)
                probabilities = torch.nn.functional.softmax(outputs.logits[0], dim=-1)
            
            # Get top predictions
            top_indices = torch.topk(probabilities, 5).indices
            top_predictions = {}
            
            for idx in top_indices:
                label = self.model.config.id2label[idx.item()]
                confidence = probabilities[idx.item()].item()
                top_predictions[label] = confidence
            
            # Check for hot dog
            is_hotdog = False
            hotdog_confidence = 0.0
            
            for label, confidence in top_predictions.items():
                if any(keyword in label.lower() for keyword in self.hotdog_keywords):
                    is_hotdog = True
                    hotdog_confidence = confidence
                    break
            
            return is_hotdog, hotdog_confidence if is_hotdog else max(top_predictions.values()), list(top_predictions.keys())[0]
            
        except Exception as e:
            print(f"Error in prediction: {e}")
            return False, 0.0, "Error"
    
    def draw_overlay(self, frame):
        """Draw detection results on frame."""
        height, width = frame.shape[:2]
        
        # Create overlay
        overlay = frame.copy()
        
        # Draw background for text
        cv2.rectangle(overlay, (10, 10), (width - 10, 150), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Title
        cv2.putText(frame, "🌭 Live Hot Dog Detector", (20, 40), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        
        # Result
        if self.is_hotdog:
            result_text = "🌭 HOT DOG DETECTED!"
            color = (0, 255, 0)  # Green
        else:
            result_text = "❌ NOT HOT DOG"
            color = (0, 0, 255)  # Red
        
        cv2.putText(frame, result_text, (20, 80), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
        
        # Confidence
        confidence_text = f"Confidence: {self.current_confidence:.1%}"
        cv2.putText(frame, confidence_text, (20, 110), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Instructions
        cv2.putText(frame, "Press 'q' to quit, 's' to save screenshot", 
                   (20, height - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
        
        # Draw detection indicator
        if self.is_hotdog:
            # Draw hot dog indicator (circle)
            cv2.circle(frame, (width - 50, 50), 30, (0, 255, 0), 5)
            cv2.putText(frame, "🌭", (width - 60, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        return frame
    
    def run(self):
        """Run the live detection."""
        print("\n🚀 Starting webcam...")
        print("Controls:")
        print("  - Press 'q' to quit")
        print("  - Press 's' to save screenshot")
        print("  - Press 'SPACE' to force detection")
        
        # Initialize camera
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("❌ Error: Could not open webcam")
            print("Make sure your webcam is connected and not being used by another app")
            return
        
        # Set camera properties
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        screenshot_counter = 0
        
        try:
            while True:
                # Read frame
                ret, frame = cap.read()
                if not ret:
                    print("❌ Error reading from webcam")
                    break
                
                # Check if it's time for detection
                current_time = time.time()
                if current_time - self.last_detection_time > self.detection_interval:
                    self.is_hotdog, self.current_confidence, top_label = self.predict_frame(frame)
                    self.current_prediction = top_label
                    self.last_detection_time = current_time
                    
                    # Print result to console
                    result = "🌭 HOT DOG!" if self.is_hotdog else "❌ NOT HOT DOG"
                    print(f"Detection: {result} | Confidence: {self.current_confidence:.1%} | Top: {top_label}")
                
                # Draw overlay
                frame = self.draw_overlay(frame)
                
                # Show frame
                cv2.imshow('🌭 Live Hot Dog Detector', frame)
                
                # Handle key presses
                key = cv2.waitKey(1) & 0xFF
                
                if key == ord('q'):
                    break
                elif key == ord('s'):
                    # Save screenshot
                    screenshot_counter += 1
                    filename = f"screenshot_{screenshot_counter}.jpg"
                    cv2.imwrite(filename, frame)
                    print(f"📸 Screenshot saved: {filename}")
                elif key == ord(' '):
                    # Force detection
                    self.is_hotdog, self.current_confidence, top_label = self.predict_frame(frame)
                    self.current_prediction = top_label
                    print(f"🔍 Forced detection: {'🌭 HOT DOG!' if self.is_hotdog else '❌ NOT HOT DOG'}")
        
        except KeyboardInterrupt:
            print("\n🛑 Interrupted by user")
        
        finally:
            # Cleanup
            cap.release()
            cv2.destroyAllWindows()
            print("👋 Live detection stopped")

def main():
    """Main function."""
    try:
        detector = LiveHotDogDetector()
        detector.run()
    except Exception as e:
        print(f"❌ Error starting live detector: {e}")
        print("Make sure you have a webcam connected and OpenCV installed correctly")

if __name__ == "__main__":
    main()