import os
from PIL import Image, ImageDraw, ImageFont

def create_mask_image():
    """Create a mask.png image in the images directory"""
    image_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'images')
    img_path = os.path.join(image_dir, 'mask.png')
    
    # Create a placeholder image with a colored background
    bg_color = (80, 80, 200, 255)  # Blue background for mask
    img = Image.new('RGBA', (200, 200), bg_color)
    
    # Add text to the image
    draw = ImageDraw.Draw(img)
    
    # Use default font
    try:
        font = ImageFont.truetype("arial.ttf", 24)
    except IOError:
        font = ImageFont.load_default()
    
    # Draw text in the center with white color for better contrast
    draw.text((100, 100), "mask", fill=(255, 255, 255, 255), font=font, anchor="mm")
    
    # Add a border
    for i in range(4):
        draw.rectangle([(i, i), (199-i, 199-i)], outline=(255, 255, 255, 255))
    
    # Save the image
    img.save(img_path, 'PNG')
    print(f"Created mask.png image")

if __name__ == "__main__":
    try:
        create_mask_image()
        print("Mask image created successfully!")
    except Exception as e:
        print(f"Error creating mask image: {e}")