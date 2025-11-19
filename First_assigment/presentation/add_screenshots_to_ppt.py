#!/usr/bin/env python3
"""
Add screenshots/images to PowerPoint presentation
Creates images from text files and adds them to the presentation
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from PIL import Image, ImageDraw, ImageFont
import os
import io

def create_image_from_text(text_file, output_image, width=800, height=600):
    """Create an image from a text file."""
    try:
        # Read text file
        with open(text_file, 'r') as f:
            lines = f.readlines()
        
        # Create image
        img = Image.new('RGB', (width, height), color='white')
        draw = ImageDraw.Draw(img)
        
        # Try to use a monospace font
        try:
            font = ImageFont.truetype("Courier New", 14)
        except:
            try:
                font = ImageFont.truetype("/System/Library/Fonts/Monaco.ttf", 14)
            except:
                font = ImageFont.load_default()
        
        # Draw text
        y = 20
        for line in lines[:30]:  # Limit to 30 lines
            draw.text((20, y), line.strip()[:80], fill='black', font=font)
            y += 20
            if y > height - 40:
                break
        
        # Save image
        img.save(output_image)
        return True
    except Exception as e:
        print(f"⚠️  Could not create image from {text_file}: {e}")
        return False

def add_images_to_presentation(pptx_file, screenshot_dir="presentation_screenshots"):
    """Add images to PowerPoint presentation."""
    
    # Open presentation
    prs = Presentation(pptx_file)
    
    # Create images directory if it doesn't exist
    images_dir = "presentation_images"
    os.makedirs(images_dir, exist_ok=True)
    
    # Map of slide numbers to image files
    image_mappings = {
        3: ("dataset_sample.txt", "Dataset Sample"),
        9: ("code_execution.txt", "Code Execution"),
        10: ("evaluation_summary.txt", "Evaluation Summary"),
        11: ("predictions_sample.txt", "Predictions Sample"),
        13: ("docker_containers.txt", "Docker Containers"),
    }
    
    # Create images from text files
    created_images = {}
    for slide_num, (text_file, description) in image_mappings.items():
        text_path = os.path.join(screenshot_dir, text_file)
        if os.path.exists(text_path):
            img_path = os.path.join(images_dir, f"slide_{slide_num}.png")
            if create_image_from_text(text_path, img_path):
                created_images[slide_num] = img_path
                print(f"✅ Created image for slide {slide_num}: {img_path}")
    
    # Add images to slides
    for slide_num, img_path in created_images.items():
        try:
            slide = prs.slides[slide_num - 1]  # 0-indexed
            
            # Find and remove placeholder shapes
            shapes_to_remove = []
            for shape in slide.shapes:
                if hasattr(shape, 'text') and ('📸' in shape.text or 'Add screenshot' in shape.text or 'Add chart' in shape.text or 'Add diagram' in shape.text):
                    shapes_to_remove.append(shape)
                elif hasattr(shape, 'shape_type') and shape.shape_type == 1:  # Rectangle placeholder
                    if hasattr(shape, 'fill') and shape.fill.fore_color.rgb == RGBColor(245, 245, 245):
                        shapes_to_remove.append(shape)
            
            # Remove placeholder shapes
            for shape in shapes_to_remove:
                sp = shape._element
                sp.getparent().remove(sp)
            
            # Add image based on slide number
            if slide_num == 3:  # Dataset sample
                slide.shapes.add_picture(img_path, Inches(5.5), Inches(1.3), Inches(4), Inches(3))
            elif slide_num == 9:  # Code execution
                slide.shapes.add_picture(img_path, Inches(5.5), Inches(1.3), Inches(4), Inches(5))
            elif slide_num == 10:  # Evaluation summary
                slide.shapes.add_picture(img_path, Inches(5.5), Inches(4.5), Inches(4), Inches(2.5))
            elif slide_num == 11:  # Predictions
                slide.shapes.add_picture(img_path, Inches(5.5), Inches(4.2), Inches(4), Inches(2.5))
            elif slide_num == 13:  # Docker/output
                slide.shapes.add_picture(img_path, Inches(5.5), Inches(1.3), Inches(4), Inches(5))
            
            print(f"✅ Added image to slide {slide_num}")
        except Exception as e:
            print(f"⚠️  Could not add image to slide {slide_num}: {e}")
    
    # Save updated presentation
    output_file = pptx_file.replace('.pptx', '_with_images.pptx')
    prs.save(output_file)
    print(f"\n✅ Updated presentation saved: {output_file}")
    return output_file

if __name__ == "__main__":
    import sys
    
    pptx_file = "Sales_Prediction_Presentation_v3.pptx"
    if not os.path.exists(pptx_file):
        print(f"❌ Error: {pptx_file} not found")
        print("   Please run create_presentation_v3.py first")
        sys.exit(1)
    
    print("=" * 80)
    print("ADDING SCREENSHOTS TO POWERPOINT")
    print("=" * 80)
    
    screenshot_dir = "presentation_screenshots"
    if not os.path.exists(screenshot_dir):
        print(f"⚠️  Screenshot directory '{screenshot_dir}' not found")
        print("   Creating placeholder images...")
        os.makedirs(screenshot_dir, exist_ok=True)
    
    # Check if PIL is available
    try:
        from PIL import Image, ImageDraw, ImageFont
        add_images_to_presentation(pptx_file, screenshot_dir)
    except ImportError:
        print("⚠️  PIL (Pillow) not installed. Installing...")
        os.system("pip install Pillow")
        try:
            from PIL import Image, ImageDraw, ImageFont
            add_images_to_presentation(pptx_file, screenshot_dir)
        except Exception as e:
            print(f"❌ Error: {e}")
            print("   Please install Pillow: pip install Pillow")
            print("   Or manually add screenshots to the PowerPoint")

