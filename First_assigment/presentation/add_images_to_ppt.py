#!/usr/bin/env python3
"""
Add created images to PowerPoint presentation
"""

from pptx import Presentation
from pptx.util import Inches
from pptx.dml.color import RGBColor
import os

def add_images_to_presentation(pptx_file, images_dir="presentation_images"):
    """Add images to PowerPoint presentation."""
    
    if not os.path.exists(pptx_file):
        print(f"❌ Error: {pptx_file} not found")
        return None
    
    # Open presentation
    prs = Presentation(pptx_file)
    
    # Image mappings: (slide_number, image_file, left, top, width, height)
    image_mappings = [
        (3, "dataset_sample.png", 5.5, 1.3, 4.0, 3.0),  # Slide 3: Dataset
        (9, "code_execution.png", 5.5, 1.3, 4.0, 5.0),  # Slide 9: Code execution
        (10, "evaluation_summary.png", 5.5, 4.5, 4.0, 2.5),  # Slide 10: Results
        (11, "predictions_sample.png", 5.5, 4.2, 4.0, 2.5),  # Slide 11: Predictions
        (12, "architecture_diagram.png", 1.0, 1.3, 8.0, 5.0),  # Slide 12: Architecture
        (13, "docker_containers.png", 5.5, 1.3, 4.0, 5.0),  # Slide 13: Docker
    ]
    
    print("=" * 80)
    print("ADDING IMAGES TO POWERPOINT")
    print("=" * 80)
    
    images_added = 0
    
    for slide_num, img_file, left, top, width, height in image_mappings:
        img_path = os.path.join(images_dir, img_file)
        
        if os.path.exists(img_path):
            try:
                slide = prs.slides[slide_num - 1]  # 0-indexed
                
                # Remove placeholder shapes (text boxes with 📸 or gray rectangles)
                shapes_to_remove = []
                for shape in slide.shapes:
                    # Check for placeholder text boxes
                    if hasattr(shape, 'text'):
                        text = shape.text
                        if '📸' in text or 'Add screenshot' in text.lower() or 'Add chart' in text.lower() or 'Add diagram' in text.lower():
                            shapes_to_remove.append(shape)
                    # Check for placeholder rectangles (gray background)
                    elif hasattr(shape, 'fill'):
                        try:
                            if hasattr(shape.fill, 'fore_color') and hasattr(shape.fill.fore_color, 'rgb'):
                                if shape.fill.fore_color.rgb == RGBColor(245, 245, 245):
                                    shapes_to_remove.append(shape)
                        except:
                            pass
                
                # Remove placeholder shapes (in reverse order to avoid index issues)
                for shape in reversed(shapes_to_remove):
                    try:
                        sp = shape._element
                        sp.getparent().remove(sp)
                    except:
                        pass
                
                # Add image
                slide.shapes.add_picture(img_path, Inches(left), Inches(top), Inches(width), Inches(height))
                print(f"✅ Added {img_file} to slide {slide_num}")
                images_added += 1
                
            except Exception as e:
                print(f"⚠️  Could not add {img_file} to slide {slide_num}: {e}")
        else:
            print(f"⚠️  Image not found: {img_path}")
    
    # Save updated presentation
    output_file = pptx_file.replace('.pptx', '_FINAL.pptx')
    prs.save(output_file)
    
    print("\n" + "=" * 80)
    print(f"PRESENTATION UPDATED")
    print("=" * 80)
    print(f"✅ Images added: {images_added}/{len(image_mappings)}")
    print(f"📁 Output file: {output_file}")
    print(f"📏 Total slides: {len(prs.slides)}")
    
    return output_file

if __name__ == "__main__":
    pptx_file = "Sales_Prediction_Presentation_v3.pptx"
    images_dir = "presentation_images"
    
    if not os.path.exists(images_dir):
        print(f"⚠️  Images directory '{images_dir}' not found")
        print("   Please run create_screenshot_images.py first")
    else:
        add_images_to_presentation(pptx_file, images_dir)

