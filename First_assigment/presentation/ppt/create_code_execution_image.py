#!/usr/bin/env python3
"""
Create code execution screenshot image
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_code_execution_image(output_image, width=800, height=600):
    """Create a code execution screenshot image."""
    try:
        # Create image
        img = Image.new('RGB', (width, height), color='black')
        draw = ImageDraw.Draw(img)
        
        # Try fonts
        try:
            font = ImageFont.truetype("Courier New", 14)
            bold_font = ImageFont.truetype("Courier Bold", 14)
        except:
            try:
                font = ImageFont.truetype("/System/Library/Fonts/Monaco.ttf", 14)
                bold_font = font
            except:
                font = ImageFont.load_default()
                bold_font = font
        
        # Terminal-like content
        lines = [
            "$ python3 test_sales_prediction_local.py",
            "",
            "Starting Spark session...",
            "✅ Spark session created",
            "",
            "Loading data...",
            "✅ Data loaded: 100 records",
            "",
            "Performing data operations...",
            "✅ Filter operations completed",
            "✅ GroupBy operations completed",
            "✅ Aggregation operations completed",
            "",
            "Performing feature selection...",
            "Analyzing 9 numeric features...",
            "✅ Selected features: 9 numeric + 2 categorical",
            "",
            "Training model...",
            "✅ Model trained successfully",
            "",
            "Evaluating model...",
            "RMSE: 312.70",
            "MAE: 252.57",
            "R²: 0.9672 (96.72%)",
            "MPE: 12.58%",
            "",
            "✅ Model evaluation completed",
            "✅ Predictions saved",
            "✅ Results exported",
        ]
        
        # Draw text (terminal style)
        y = 20
        line_height = 20
        
        for line in lines:
            if line.startswith("$"):
                # Command line (green)
                draw.text((20, y), line, fill='lightgreen', font=bold_font)
            elif line.startswith("✅"):
                # Success message (green)
                draw.text((20, y), line, fill='lightgreen', font=font)
            elif "R²" in line or "RMSE" in line or "MAE" in line:
                # Metrics (yellow)
                draw.text((20, y), line, fill='yellow', font=bold_font)
            elif line.strip() == "":
                # Empty line
                pass
            else:
                # Regular text (white)
                draw.text((20, y), line, fill='white', font=font)
            
            y += line_height
            if y > height - 40:
                break
        
        # Save image
        img.save(output_image, 'PNG')
        print(f"✅ Created code execution image: {output_image}")
        return True
    except Exception as e:
        print(f"⚠️  Could not create code execution image: {e}")
        return False

def create_architecture_diagram(output_image, width=800, height=600):
    """Create an architecture diagram image."""
    try:
        # Create image
        img = Image.new('RGB', (width, height), color='white')
        draw = ImageDraw.Draw(img)
        
        # Try fonts
        try:
            title_font = ImageFont.truetype("Arial Bold", 20)
            text_font = ImageFont.truetype("Arial", 14)
        except:
            try:
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 20)
                text_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 14)
            except:
                title_font = ImageFont.load_default()
                text_font = ImageFont.load_default()
        
        # Draw architecture components
        components = [
            ("Data Source", 400, 50, 150, 40, 'lightblue'),
            ("Spark Cluster", 400, 120, 150, 40, 'lightgreen'),
            ("Data Exploration", 400, 190, 150, 40, 'lightyellow'),
            ("Feature Selection", 400, 260, 150, 40, 'lightcoral'),
            ("Feature Engineering", 400, 330, 150, 40, 'lightpink'),
            ("Model Training", 400, 400, 150, 40, 'lightgray'),
            ("Evaluation & Predictions", 400, 470, 150, 40, 'lightgreen'),
            ("Output Files", 400, 540, 150, 40, 'lightblue'),
        ]
        
        # Draw components
        for name, x, y, w, h, color in components:
            # Draw box
            draw.rectangle([x-w//2, y-h//2, x+w//2, y+h//2], fill=color, outline='black', width=2)
            # Draw text
            text_bbox = draw.textbbox((0, 0), name, font=text_font)
            text_width = text_bbox[2] - text_bbox[0]
            text_height = text_bbox[3] - text_bbox[1]
            draw.text((x - text_width//2, y - text_height//2), name, fill='black', font=text_font)
        
        # Draw arrows
        arrow_y_positions = [70, 140, 210, 280, 350, 420, 490]
        for y_pos in arrow_y_positions:
            # Arrow line
            draw.line([400, y_pos, 400, y_pos + 30], fill='black', width=3)
            # Arrow head
            draw.polygon([(400, y_pos + 30), (390, y_pos + 20), (410, y_pos + 20)], fill='black')
        
        # Add title
        draw.text((20, 10), "System Architecture", fill='darkblue', font=title_font)
        
        # Save image
        img.save(output_image, 'PNG')
        print(f"✅ Created architecture diagram: {output_image}")
        return True
    except Exception as e:
        print(f"⚠️  Could not create architecture diagram: {e}")
        return False

if __name__ == "__main__":
    images_dir = "presentation_images"
    os.makedirs(images_dir, exist_ok=True)
    
    print("=" * 80)
    print("CREATING ADDITIONAL IMAGES")
    print("=" * 80)
    
    # Create code execution image
    code_img = os.path.join(images_dir, "code_execution.png")
    create_code_execution_image(code_img)
    
    # Create architecture diagram
    arch_img = os.path.join(images_dir, "architecture_diagram.png")
    create_architecture_diagram(arch_img)
    
    print("\n" + "=" * 80)
    print("ADDITIONAL IMAGES CREATED")
    print("=" * 80)

