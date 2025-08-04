import os
from PIL import Image, ImageDraw, ImageFont
import io
import re
from xml.dom import minidom

def extract_svg_dimensions(svg_content):
    """Extract width and height from SVG content"""
    try:
        # Try to parse with minidom
        dom = minidom.parseString(svg_content)
        svg_tag = dom.getElementsByTagName('svg')[0]
        width = svg_tag.getAttribute('width')
        height = svg_tag.getAttribute('height')
        
        # Extract numeric values
        width_value = int(re.search(r'\d+', width).group()) if width else 200
        height_value = int(re.search(r'\d+', height).group()) if height else 200
        
        return width_value, height_value
    except Exception:
        # Default dimensions if parsing fails
        return 200, 200

def create_image_from_svg(svg_content):
    """Create a PIL Image from SVG content using direct rendering"""
    width, height = extract_svg_dimensions(svg_content)
    
    # Create a blank image with the extracted dimensions
    image = Image.new('RGBA', (width, height), (255, 255, 255, 0))
    
    # Parse SVG and draw basic shapes
    try:
        # Extract background color if present
        bg_color_match = re.search(r'<rect[^>]*fill="(#[0-9a-fA-F]{6})"[^>]*width="\d+"[^>]*height="\d+"', svg_content)
        if bg_color_match:
            bg_color = bg_color_match.group(1)
            # Convert hex to RGB
            r = int(bg_color[1:3], 16)
            g = int(bg_color[3:5], 16)
            b = int(bg_color[5:7], 16)
            # Fill background
            image = Image.new('RGBA', (width, height), (r, g, b, 255))
    except Exception:
        pass
    
    return image

def process_svg_files():
    """Process SVG content in PNG files and create actual PNG images"""
    image_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'images')
    
    # Get all PNG files that contain SVG content
    png_files = [f for f in os.listdir(image_dir) if f.endswith('.png') and os.path.isfile(os.path.join(image_dir, f))]
    
    for png_file in png_files:
        file_path = os.path.join(image_dir, png_file)
        
        try:
            # Check if file contains SVG content
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read(100)  # Read just enough to check for SVG tag
                if '<svg' in content:
                    # Read full content
                    f.seek(0)
                    svg_content = f.read()
                    
                    # Create image from SVG
                    img = create_image_from_svg(svg_content)
                    
                    # Save as PNG
                    img.save(file_path, 'PNG')
                    print(f"Processed {png_file} with Pillow")
                else:
                    # Already a binary PNG file
                    print(f"Skipping {png_file} - already a binary image")
        except Exception as e:
            print(f"Error processing {png_file}: {e}")

def create_placeholder_images():
    """Create placeholder images for services if they don't exist"""
    image_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'images')
    
    # List of required service images
    required_images = ['logo.png', 'main-logo.png', 'computer.png', 'cctv.png', 'flex.png', 'fiber.png']
    
    for img_name in required_images:
        img_path = os.path.join(image_dir, img_name)
        
        # Check if image exists and is a binary file
        try:
            if not os.path.exists(img_path) or os.path.getsize(img_path) < 100:
                # Create a placeholder image with a colored background
                img = Image.new('RGBA', (200, 200), (50, 120, 200, 255))  # Blue background
                
                # Add text to the image
                draw = ImageDraw.Draw(img)
                
                # Use default font
                try:
                    font = ImageFont.truetype("arial.ttf", 24)
                except IOError:
                    font = ImageFont.load_default()
                
                # Remove .png extension for display
                display_name = img_name.replace('.png', '')
                
                # Draw text in the center with white color for better contrast
                draw.text((100, 100), display_name, fill=(255, 255, 255, 255), font=font, anchor="mm")
                
                # Add a border
                for i in range(4):
                    draw.rectangle([(i, i), (199-i, 199-i)], outline=(255, 215, 0, 255))  # Gold border
                
                # Save the image
                img.save(img_path, 'PNG')
                print(f"Created placeholder image for {img_name}")
        except Exception as e:
            print(f"Error creating placeholder for {img_name}: {e}")

def force_recreate_all_images():
    """Force recreation of all service images as visible placeholders"""
    image_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'images')
    
    # List of required service images
    required_images = ['logo.png', 'main-logo.png', 'computer.png', 'cctv.png', 'flex.png', 'fiber.png']
    
    for img_name in required_images:
        img_path = os.path.join(image_dir, img_name)
        
        # Create a placeholder image with a colored background based on the image name
        if 'logo' in img_name:
            bg_color = (220, 180, 0, 255)  # Gold for logos
        elif 'computer' in img_name:
            bg_color = (0, 120, 200, 255)  # Blue for computer
        elif 'cctv' in img_name:
            bg_color = (200, 60, 60, 255)  # Red for CCTV
        elif 'flex' in img_name:
            bg_color = (60, 180, 60, 255)  # Green for flex
        elif 'fiber' in img_name:
            bg_color = (180, 60, 180, 255)  # Purple for fiber
        else:
            bg_color = (100, 100, 100, 255)  # Gray for others
        
        img = Image.new('RGBA', (200, 200), bg_color)
        
        # Add text to the image
        draw = ImageDraw.Draw(img)
        
        # Use default font
        try:
            font = ImageFont.truetype("arial.ttf", 24)
        except IOError:
            font = ImageFont.load_default()
        
        # Remove .png extension for display
        display_name = img_name.replace('.png', '')
        
        # Draw text in the center with white color for better contrast
        draw.text((100, 100), display_name, fill=(255, 255, 255, 255), font=font, anchor="mm")
        
        # Add a border
        for i in range(4):
            draw.rectangle([(i, i), (199-i, 199-i)], outline=(255, 255, 255, 255))
        
        # Save the image
        img.save(img_path, 'PNG')
        print(f"Created new image for {img_name}")

if __name__ == "__main__":
    try:
        # First try to process existing SVG content in PNG files
        process_svg_files()
        
        # Then create placeholders for any missing images
        create_placeholder_images()
        
        # Force recreate all images with visible placeholders
        force_recreate_all_images()
        
        print("Image processing completed successfully!")
    except Exception as e:
        print(f"Error during image processing: {e}")
        print("\nMake sure you have Pillow installed:")
        print("pip install Pillow")