# Sample Images for Testing

To test the Not Hot Dogs detector, please add some sample images to this directory:

## Recommended Hot Dog Images:
- Classic hot dog in a bun
- Corn dog
- Chili dog
- Various sausages

## Recommended Non-Hot Dog Images:
- Pizza
- Hamburger
- Sandwich
- Fruit
- Vegetables
- Other foods

## Sample URLs you can test with:
You can use these URLs directly with the detector:

### Hot Dog Images:
- https://upload.wikimedia.org/wikipedia/commons/thumb/f/fb/Hotdog_-_Evan_Swigart.jpg/1200px-Hotdog_-_Evan_Swigart.jpg
- https://upload.wikimedia.org/wikipedia/commons/thumb/5/53/Hot_dog_with_mustard.png/1200px-Hot_dog_with_mustard.png

### Non-Hot Dog Images:
- https://upload.wikimedia.org/wikipedia/commons/thumb/a/a3/Eq_it-na_pizza-margherita_sep2005_sml.jpg/1200px-Eq_it-na_pizza-margherita_sep2005_sml.jpg
- https://upload.wikimedia.org/wikipedia/commons/thumb/6/6a/Hamburger_patty.jpg/1200px-Hamburger_patty.jpg

## Usage:
```bash
# Test with a single image
python hotdog_detector.py sample_images/hotdog.jpg

# Test with multiple images
python hotdog_detector.py sample_images/*.jpg

# Test with URLs
python hotdog_detector.py "https://upload.wikimedia.org/wikipedia/commons/thumb/f/fb/Hotdog_-_Evan_Swigart.jpg/1200px-Hotdog_-_Evan_Swigart.jpg"

# Batch process all images in this directory
python batch_processor.py sample_images
```