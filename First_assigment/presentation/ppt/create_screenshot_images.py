#!/usr/bin/env python3
"""
Create screenshot images from text files for PowerPoint presentation
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_image_from_text(text_file, output_image, width=800, height=600, bg_color='white', text_color='black'):
    """Create an image from a text file."""
    try:
        # Read text file
        with open(text_file, 'r') as f:
            lines = [line.rstrip() for line in f.readlines()]
        
        # Create image with border
        img = Image.new('RGB', (width, height), color=bg_color)
        draw = ImageDraw.Draw(img)
        
        # Draw border
        draw.rectangle([5, 5, width-5, height-5], outline='gray', width=2)
        
        # Try to use a monospace font
        try:
            font_size = 16
            font = ImageFont.truetype("Courier New", font_size)
        except:
            try:
                font = ImageFont.truetype("/System/Library/Fonts/Monaco.ttf", 16)
            except:
                try:
                    font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf", 16)
                except:
                    font = ImageFont.load_default()
        
        # Calculate text position
        y = 30
        line_height = 22
        max_width = width - 40
        max_lines = (height - 60) // line_height
        
        # Draw text lines
        for i, line in enumerate(lines[:max_lines]):
            # Truncate long lines
            if len(line) > 70:
                line = line[:67] + "..."
            
            # Draw text with slight shadow for readability
            draw.text((25, y + 1), line, fill='lightgray', font=font)
            draw.text((24, y), line, fill=text_color, font=font)
            
            y += line_height
            if y > height - 40:
                break
        
        # Save image
        img.save(output_image, 'PNG')
        print(f"✅ Created image: {output_image}")
        return True
    except Exception as e:
        print(f"⚠️  Could not create image from {text_file}: {e}")
        return False

def create_evaluation_summary_image(text_file, output_image, width=800, height=600):
    """Create a formatted image from evaluation summary."""
    try:
        # Read text file
        with open(text_file, 'r') as f:
            content = f.read()
        
        # Create image
        img = Image.new('RGB', (width, height), color='white')
        draw = ImageDraw.Draw(img)
        
        # Draw border
        draw.rectangle([5, 5, width-5, height-5], outline='darkblue', width=3)
        
        # Try fonts
        try:
            title_font = ImageFont.truetype("Arial Bold", 24)
            header_font = ImageFont.truetype("Arial Bold", 18)
            text_font = ImageFont.truetype("Courier New", 14)
        except:
            try:
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
                header_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 18)
                text_font = ImageFont.truetype("/System/Library/Fonts/Monaco.ttf", 14)
            except:
                title_font = ImageFont.load_default()
                header_font = ImageFont.load_default()
                text_font = ImageFont.load_default()
        
        # Draw title
        draw.text((20, 20), "EVALUATION SUMMARY", fill='darkblue', font=title_font)
        
        # Draw content
        y = 60
        for line in content.split('\n')[:25]:
            if line.strip():
                if 'R²' in line or 'RMSE' in line or 'MAE' in line:
                    draw.text((30, y), line.strip(), fill='darkgreen', font=header_font)
                else:
                    draw.text((30, y), line.strip(), fill='black', font=text_font)
                y += 22
                if y > height - 40:
                    break
        
        # Save image
        img.save(output_image, 'PNG')
        print(f"✅ Created evaluation summary image: {output_image}")
        return True
    except Exception as e:
        print(f"⚠️  Could not create evaluation summary image: {e}")
        return False

def main():
    """Create all screenshot images."""
    screenshot_dir = "presentation_screenshots"
    images_dir = "presentation_images"
    
    # Create images directory
    os.makedirs(images_dir, exist_ok=True)
    
    # Image mappings
    images_to_create = {
        "dataset_sample.txt": ("dataset_sample.png", 800, 500),
        "predictions_sample.txt": ("predictions_sample.png", 800, 500),
        "docker_containers.txt": ("docker_containers.png", 800, 500),
        "evaluation_summary.txt": ("evaluation_summary.png", 800, 600),
    }
    
    print("=" * 80)
    print("CREATING SCREENSHOT IMAGES")
    print("=" * 80)
    
    for text_file, (img_file, width, height) in images_to_create.items():
        text_path = os.path.join(screenshot_dir, text_file)
        img_path = os.path.join(images_dir, img_file)
        
        if os.path.exists(text_path):
            if text_file == "evaluation_summary.txt":
                create_evaluation_summary_image(text_path, img_path, width, height)
            else:
                create_image_from_text(text_path, img_path, width, height)
        else:
            print(f"⚠️  Text file not found: {text_path}")
    
    print("\n" + "=" * 80)
    print("SCREENSHOT IMAGES CREATED")
    print("=" * 80)
    print(f"📁 Images saved to: {images_dir}/")
    print("\nNext: Run add_screenshots_to_ppt.py to add images to PowerPoint")

if __name__ == "__main__":
    try:
        from PIL import Image, ImageDraw, ImageFont
        main()
    except ImportError:
        print("❌ Error: PIL (Pillow) not installed")
        print("   Please install it using: pip install Pillow")
        print("   Then run this script again")

