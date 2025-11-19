#!/usr/bin/env python3
"""
Generate Comprehensive PowerPoint Presentation for Housing Price Prediction Project
15 slides covering all aspects: problem, methodology, implementation, results, outputs
Requires: pip install python-pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
import os
import sys

def create_presentation():
    """Create comprehensive PowerPoint presentation for Housing Price Prediction project (15 slides)."""
    
    # Create presentation object
    prs = Presentation()
    
    # Set slide dimensions (16:9 aspect ratio)
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Define colors
    title_color = RGBColor(31, 78, 121)  # Dark blue
    subtitle_color = RGBColor(68, 114, 196)  # Blue
    text_color = RGBColor(0, 0, 0)  # Black
    accent_color = RGBColor(237, 125, 49)  # Orange
    success_color = RGBColor(0, 128, 0)  # Green
    warning_color = RGBColor(255, 165, 0)  # Orange
    
    # ===== SLIDE 1: Title Slide =====
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(240, 240, 240)
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.text = "Housing Price Prediction using Spark MLlib"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(44)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    title_para.alignment = PP_ALIGN.CENTER
    
    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(3.5), Inches(8), Inches(0.8))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "Apache Spark MLlib & PySpark\nFeature Selection, Filtering, GroupBy, Aggregation & Linear Regression"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = Pt(24)
    subtitle_para.font.color.rgb = subtitle_color
    subtitle_para.alignment = PP_ALIGN.CENTER
    
    info_box = slide.shapes.add_textbox(Inches(1), Inches(5), Inches(8), Inches(2))
    info_frame = info_box.text_frame
    info_frame.text = "Big Data Analytics Project\n\nStudent: [Your Name]\nCourse: Big Data Analytics\nDate: November 2024"
    info_para = info_frame.paragraphs[0]
    info_para.font.size = Pt(18)
    info_para.font.color.rgb = text_color
    info_para.alignment = PP_ALIGN.CENTER
    
    # ===== SLIDE 2: Problem Statement =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Problem Statement"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Business Challenge:"
    p = tf.add_paragraph()
    p.text = "• Predict housing prices accurately for real estate market analysis"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Help buyers and sellers make informed decisions"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Analyze factors that influence property values"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Solution Approach:"
    p = tf.add_paragraph()
    p.text = "• Machine Learning: Linear Regression with PySpark MLlib"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Feature Selection: Correlation-based analysis (8 features selected)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Data Operations: Filter, GroupBy, Aggregation on ~50,000 records"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Distributed Computing: Apache Spark Cluster (Docker)"
    p.level = 1
    
    for para in tf.paragraphs:
        para.font.size = Pt(20)
        para.space_after = Pt(8)
    
    # ===== SLIDE 3: Dataset Overview =====
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Dataset Overview"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Dataset info
    info_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(4.5), Inches(3))
    info_frame = info_box.text_frame
    info_frame.text = "Dataset Characteristics:"
    p = info_frame.add_paragraph()
    p.text = "• Total Records: ~50,000 properties"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "• Features: 22 input + 1 target (price)"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "• Numeric Features: 20"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "  - bedrooms, bathrooms, sqft_living, sqft_lot"
    p.level = 2
    p = info_frame.add_paragraph()
    p.text = "  - floors, waterfront, view, condition, grade"
    p.level = 2
    p = info_frame.add_paragraph()
    p.text = "  - sqft_above, sqft_basement, yr_built, yr_renovated"
    p.level = 2
    p = info_frame.add_paragraph()
    p.text = "  - zipcode, lat, long, sqft_living15, sqft_lot15"
    p.level = 2
    p = info_frame.add_paragraph()
    p.text = "• Categorical Features: 2"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "  - city, neighborhood"
    p.level = 2
    p = info_frame.add_paragraph()
    p.text = "• Target Variable: price (house price in $)"
    p.level = 1
    
    for para in info_frame.paragraphs:
        para.font.size = Pt(16)
        para.space_after = Pt(4)
    
    # Image placeholder for dataset sample
    img_placeholder = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.5), Inches(1.3), Inches(4), Inches(3))
    img_placeholder.fill.solid()
    img_placeholder.fill.fore_color.rgb = RGBColor(245, 245, 245)
    img_placeholder.line.color.rgb = RGBColor(200, 200, 200)
    img_placeholder.line.width = Pt(2)
    
    img_note = slide.shapes.add_textbox(Inches(5.5), Inches(2.5), Inches(4), Inches(1))
    img_note_frame = img_note.text_frame
    img_note_frame.text = "📸 Dataset Sample\n\nAdd screenshot of:\n• CSV file sample\n• First 5-10 rows\n• Column headers"
    img_note_para = img_note_frame.paragraphs[0]
    img_note_para.font.size = Pt(14)
    img_note_para.font.italic = True
    img_note_para.font.color.rgb = RGBColor(128, 128, 128)
    img_note_para.alignment = PP_ALIGN.CENTER
    
    # Sample data table
    sample_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.5), Inches(9), Inches(2.5))
    sample_frame = sample_box.text_frame
    sample_frame.text = "Sample Data Statistics:"
    p = sample_frame.add_paragraph()
    p.text = "Price Range: $427,595 - $1,382,523 | Avg: $875,395"
    p.font.name = "Courier New"
    p.font.size = Pt(12)
    p = sample_frame.add_paragraph()
    p.text = "Bedrooms: 1-7 (Avg: 3.06) | Bathrooms: 1-4 (Avg: 2.32)"
    p.font.name = "Courier New"
    p.font.size = Pt(12)
    p = sample_frame.add_paragraph()
    p.text = "Sqft Living: 500 - 4,698 (Avg: 1,999)"
    p.font.name = "Courier New"
    p.font.size = Pt(12)
    p = sample_frame.add_paragraph()
    p.text = "Cities: Seattle, Bellevue, Redmond, Renton, Kirkland, etc."
    p.font.name = "Courier New"
    p.font.size = Pt(12)
    
    # ===== SLIDE 4: Methodology =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Methodology - ML Pipeline"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Complete ML Pipeline Stages:"
    p = tf.add_paragraph()
    p.text = "1. Data Loading & Exploration: Load CSV, schema analysis, statistics"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "2. Data Filtering: Price range, year built, waterfront, bedrooms, city"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "3. GroupBy & Aggregation: Average price by city, bedrooms, condition"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "4. Feature Selection: Correlation analysis (8 features selected)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "5. Feature Engineering: Cleaning, standardization, vector assembly"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "6. Model Training: Linear Regression (train/test split: 80/20)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "7. Model Evaluation: RMSE, R² metrics on test set"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "8. Results Export: Model, predictions (CSV/Parquet), evaluation summary"
    p.level = 1
    
    for para in tf.paragraphs:
        para.font.size = Pt(20)
        para.space_after = Pt(6)
    
    # ===== SLIDE 5: Feature Selection =====
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Feature Selection - Correlation Analysis"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Feature selection info
    info_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(4.5), Inches(3))
    info_frame = info_box.text_frame
    info_frame.text = "Correlation Analysis:"
    p = info_frame.add_paragraph()
    p.text = "• Calculate correlation between each feature and price"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "• Select features with correlation >= 0.1"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "• Results: 8 features selected"
    p.level = 1
    p.font.bold = True
    p.font.color.rgb = success_color
    p = info_frame.add_paragraph()
    p.text = "Selected Features (by importance):"
    p = info_frame.add_paragraph()
    p.text = "1. sqft_living (0.8229)"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "2. sqft_above (0.8229)"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "3. grade (0.2686)"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "4. bedrooms (0.1672)"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "5. waterfront (0.1424)"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "6. bathrooms (0.1270)"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "7. view (0.1257)"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "8. condition (0.0780)"
    p.level = 1
    
    for para in info_frame.paragraphs:
        para.font.size = Pt(16)
        para.space_after = Pt(4)
    
    # Benefits box
    benefits_box = slide.shapes.add_textbox(Inches(5.5), Inches(1.3), Inches(4), Inches(3))
    benefits_frame = benefits_box.text_frame
    benefits_frame.text = "Benefits:"
    p = benefits_frame.add_paragraph()
    p.text = "✅ Reduces model complexity"
    p.level = 1
    p = benefits_frame.add_paragraph()
    p.text = "✅ Improves training speed"
    p.level = 1
    p = benefits_frame.add_paragraph()
    p.text = "✅ Focuses on relevant features"
    p.level = 1
    p = benefits_frame.add_paragraph()
    p.text = "✅ Better model performance"
    p.level = 1
    p = benefits_frame.add_paragraph()
    p.text = "✅ Reduces overfitting risk"
    p.level = 1
    
    for para in benefits_frame.paragraphs:
        para.font.size = Pt(16)
        para.space_after = Pt(4)
    
    benefits_box.fill.solid()
    benefits_box.fill.fore_color.rgb = RGBColor(240, 255, 240)
    benefits_box.line.color.rgb = RGBColor(200, 200, 200)
    benefits_box.line.width = Pt(1)
    
    # ===== SLIDE 6: Data Operations =====
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Data Operations: Filter, GroupBy, Aggregation"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Code examples
    code_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(9), Inches(5.5))
    code_frame = code_box.text_frame
    code_frame.word_wrap = True
    code_text = """FILTER Examples:
# Filter by price range
filtered = df.filter((col("price") >= 500000) & (col("price") <= 1000000))
# Result: ~40,075 properties

# Filter by year built
recent = df.filter(col("yr_built") > 2000)
# Result: ~7,645 properties

# Filter by waterfront
waterfront_props = df.filter(col("waterfront") == 1)
# Result: ~2,405 properties

GROUPBY & AGGREGATION Examples:
# Average price by city
city_avg = df.groupBy("city").agg(
    avg("price").alias("avg_price"),
    count("id").alias("property_count")
)
# Result: Bellevue ($901,439), Redmond ($883,149), Seattle ($878,361)

# Statistics by bedrooms
bedroom_stats = df.groupBy("bedrooms").agg(
    count("id").alias("count"),
    avg("price").alias("avg_price")
)
# Result: 1-7 bedrooms with price statistics"""
    
    code_frame.text = code_text
    for para in code_frame.paragraphs:
        para.font.name = "Courier New"
        para.font.size = Pt(13)
        para.space_after = Pt(4)
    
    code_box.fill.solid()
    code_box.fill.fore_color.rgb = RGBColor(245, 245, 245)
    code_box.line.color.rgb = RGBColor(200, 200, 200)
    code_box.line.width = Pt(1)
    
    # ===== SLIDE 7: Feature Engineering =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Feature Engineering"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Preprocessing Steps:"
    p = tf.add_paragraph()
    p.text = "1. Data Cleaning: Remove nulls, handle missing values"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "2. Type Casting: Ensure correct data types (Double, Integer)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "3. Feature Standardization: StandardScaler for numeric features"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   • Normalizes features to mean=0, std=1"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "   • Improves model convergence"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "4. Vector Assembly: Combine 8 selected features into feature vector"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   • Input: 8 individual features"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "   • Output: Single feature vector for MLlib"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "5. Train/Test Split: 80% training (16,069 records), 20% test (2,002 records)"
    p.level = 1
    p.font.bold = True
    p.font.color.rgb = success_color
    
    for para in tf.paragraphs:
        para.font.size = Pt(20)
        para.space_after = Pt(8)
    
    # ===== SLIDE 8: Model Architecture =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Model Architecture - Linear Regression"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Linear Regression Model:"
    p = tf.add_paragraph()
    p.text = "Formula: Price = β₀ + β₁×sqft_living + β₂×sqft_above + ... + β₈×condition"
    p.level = 1
    p.font.name = "Courier New"
    p.font.size = Pt(16)
    p = tf.add_paragraph()
    p.text = "Model Configuration:"
    p = tf.add_paragraph()
    p.text = "• Algorithm: Linear Regression (MLlib)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Features: 8 features (after selection)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Training Set: 16,069 records (80%)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Test Set: 2,002 records (20%)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Feature Scaling: StandardScaler applied"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Intercept: $873,467.07"
    p.level = 1
    p.font.bold = True
    p.font.color.rgb = success_color
    
    for para in tf.paragraphs:
        if para.font.name != "Courier New":
            para.font.size = Pt(20)
        para.space_after = Pt(8)
    
    # ===== SLIDE 9: Implementation - Code Structure =====
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Implementation - Code Structure"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Code structure (left side)
    code_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(4.5), Inches(5))
    code_frame = code_box.text_frame
    code_frame.word_wrap = True
    code_text = """# 1. Create Spark Session
spark = create_spark_session(
    "HousingPricePrediction",
    master="spark://spark-master:7077"
)

# 2. Load & Explore Data
df = spark.read.csv("housing_dataset.csv",
                    header=True, inferSchema=True)
df = load_and_explore_data(spark, input_path)

# 3. Filter Operations
filtered = filter_data(spark, df)

# 4. GroupBy & Aggregation
aggregated = groupby_aggregation(spark, df)

# 5. Feature Selection
selected = feature_selection(spark, df)

# 6. Prepare Features
prepared = prepare_features(spark, df, selected)

# 7. Train Model
model = train_linear_regression(
    spark, prepared, output_dir
)

# 8. Evaluate & Save
predictions = model.transform(test_data)
evaluate_model(predictions, output_dir)"""
    
    code_frame.text = code_text
    for para in code_frame.paragraphs:
        para.font.name = "Courier New"
        para.font.size = Pt(11)
        para.space_after = Pt(3)
    
    code_box.fill.solid()
    code_box.fill.fore_color.rgb = RGBColor(245, 245, 245)
    code_box.line.color.rgb = RGBColor(200, 200, 200)
    code_box.line.width = Pt(1)
    
    # Image placeholder for code execution (right side)
    img_placeholder = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.5), Inches(1.3), Inches(4), Inches(5))
    img_placeholder.fill.solid()
    img_placeholder.fill.fore_color.rgb = RGBColor(245, 245, 245)
    img_placeholder.line.color.rgb = RGBColor(200, 200, 200)
    img_placeholder.line.width = Pt(2)
    
    img_note = slide.shapes.add_textbox(Inches(5.5), Inches(3), Inches(4), Inches(2))
    img_note_frame = img_note.text_frame
    img_note_frame.text = "📸 Code Execution Screenshot\n\nAdd screenshot of:\n• Terminal running script\n• Feature selection output\n• Model training progress\n• Spark cluster status"
    img_note_para = img_note_frame.paragraphs[0]
    img_note_para.font.size = Pt(14)
    img_note_para.font.italic = True
    img_note_para.font.color.rgb = RGBColor(128, 128, 128)
    img_note_para.alignment = PP_ALIGN.CENTER
    
    # ===== SLIDE 10: Results - Model Performance =====
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Results: Model Performance Metrics"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Results table
    results_data = [
        ["Metric", "Training", "Test", "Interpretation"],
        ["RMSE", "$59,221.28", "$60,172.83", "Low prediction error"],
        ["R²", "0.8254", "0.8150", "81.50% variance explained"],
        ["Records", "16,069", "2,002", "Train/Test split"],
    ]
    
    table = slide.shapes.add_table(len(results_data), len(results_data[0]), 
                                   Inches(0.5), Inches(1.5), Inches(9), Inches(2.5)).table
    
    for i, row_data in enumerate(results_data):
        for j, cell_data in enumerate(row_data):
            cell = table.cell(i, j)
            cell.text = cell_data
            cell.fill.solid()
            if i == 0:
                cell.fill.fore_color.rgb = title_color
                for para in cell.text_frame.paragraphs:
                    para.font.color.rgb = RGBColor(255, 255, 255)
                    para.font.bold = True
                    para.font.size = Pt(14)
            elif i == 2:  # R² row
                cell.fill.fore_color.rgb = RGBColor(255, 242, 204)
                for para in cell.text_frame.paragraphs:
                    para.font.bold = True
                    para.font.size = Pt(16)
                    if j == 2:
                        para.font.color.rgb = success_color
            else:
                cell.fill.fore_color.rgb = RGBColor(255, 255, 255)
                for para in cell.text_frame.paragraphs:
                    para.font.size = Pt(12)
    
    # Interpretation
    interp_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.5), Inches(4.5), Inches(2.5))
    interp_frame = interp_box.text_frame
    interp_frame.text = "Model Interpretation:"
    p = interp_frame.add_paragraph()
    p.text = "✅ Strong Model Performance"
    p.font.bold = True
    p.font.size = Pt(22)
    p.font.color.rgb = success_color
    p = interp_frame.add_paragraph()
    p.text = "• R² = 0.8150 (81.50%)"
    p.font.bold = True
    p.font.size = Pt(18)
    p = interp_frame.add_paragraph()
    p.text = "• Model explains 81.50% of price variance"
    p.font.size = Pt(16)
    p = interp_frame.add_paragraph()
    p.text = "• RMSE = $60,173 (reasonable for price range)"
    p.font.size = Pt(16)
    p = interp_frame.add_paragraph()
    p.text = "• Training and test metrics are close (good generalization)"
    p.font.size = Pt(16)
    
    for para in interp_frame.paragraphs[2:]:
        para.space_after = Pt(4)
    
    # Image placeholder for results visualization (right side)
    img_placeholder = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.5), Inches(4.5), Inches(4), Inches(2.5))
    img_placeholder.fill.solid()
    img_placeholder.fill.fore_color.rgb = RGBColor(245, 245, 245)
    img_placeholder.line.color.rgb = RGBColor(200, 200, 200)
    img_placeholder.line.width = Pt(2)
    
    img_note = slide.shapes.add_textbox(Inches(5.5), Inches(5.2), Inches(4), Inches(1))
    img_note_frame = img_note.text_frame
    img_note_frame.text = "📸 Results Visualization\n\nAdd chart showing:\n• R² score (0.8150)\n• RMSE comparison\n• Actual vs Predicted scatter plot"
    img_note_para = img_note_frame.paragraphs[0]
    img_note_para.font.size = Pt(12)
    img_note_para.font.italic = True
    img_note_para.font.color.rgb = RGBColor(128, 128, 128)
    img_note_para.alignment = PP_ALIGN.CENTER
    
    # ===== SLIDE 11: Feature Importance =====
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Feature Importance Analysis"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Feature importance table
    feature_data = [
        ["Rank", "Feature", "Importance", "Correlation"],
        ["1", "sqft_living", "58,602.17", "0.8229"],
        ["2", "sqft_above", "58,599.54", "0.8229"],
        ["3", "grade", "38,718.28", "0.2686"],
        ["4", "bedrooms", "23,701.26", "0.1672"],
        ["5", "waterfront", "20,604.39", "0.1424"],
        ["6", "bathrooms", "18,044.04", "0.1270"],
        ["7", "view", "17,711.20", "0.1257"],
        ["8", "condition", "10,299.26", "0.0780"],
    ]
    
    table = slide.shapes.add_table(len(feature_data), len(feature_data[0]), 
                                   Inches(0.5), Inches(1.5), Inches(9), Inches(4)).table
    
    for i, row_data in enumerate(feature_data):
        for j, cell_data in enumerate(row_data):
            cell = table.cell(i, j)
            cell.text = cell_data
            cell.fill.solid()
            if i == 0:
                cell.fill.fore_color.rgb = title_color
                for para in cell.text_frame.paragraphs:
                    para.font.color.rgb = RGBColor(255, 255, 255)
                    para.font.bold = True
                    para.font.size = Pt(12)
            elif i <= 2:  # Top 3 features
                cell.fill.fore_color.rgb = RGBColor(255, 242, 204)
                for para in cell.text_frame.paragraphs:
                    para.font.bold = True
                    para.font.size = Pt(11)
            else:
                cell.fill.fore_color.rgb = RGBColor(255, 255, 255)
                for para in cell.text_frame.paragraphs:
                    para.font.size = Pt(11)
    
    # Summary box
    summary_box = slide.shapes.add_textbox(Inches(0.5), Inches(5.8), Inches(9), Inches(1.2))
    summary_frame = summary_box.text_frame
    summary_frame.text = "Key Insights:"
    p = summary_frame.add_paragraph()
    p.text = "• Square footage (living & above) are the most important factors (58K+ importance)"
    p.level = 1
    p = summary_frame.add_paragraph()
    p.text = "• Property grade is the 3rd most important feature (38K+ importance)"
    p.level = 1
    p = summary_frame.add_paragraph()
    p.text = "• Location features (waterfront, view) also significantly impact price"
    p.level = 1
    
    for para in summary_frame.paragraphs:
        para.font.size = Pt(14)
        para.space_after = Pt(4)
    
    # ===== SLIDE 12: Sample Predictions =====
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Results: Sample Predictions"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Predictions table
    pred_data = [
        ["Actual Price", "Predicted Price", "Error", "Error %"],
        ["$620,603", "$561,112", "-$59,491", "-9.6%"],
        ["$732,136", "$715,263", "-$16,873", "-2.3%"],
        ["$689,277", "$591,363", "-$97,914", "-14.2%"],
        ["$724,699", "$701,656", "-$23,043", "-3.2%"],
        ["$577,678", "$599,566", "+$21,888", "+3.8%"],
        ["$838,687", "$797,808", "-$40,879", "-4.9%"],
    ]
    
    table = slide.shapes.add_table(len(pred_data), len(pred_data[0]), 
                                   Inches(0.5), Inches(1.3), Inches(9), Inches(2.5)).table
    
    for i, row_data in enumerate(pred_data):
        for j, cell_data in enumerate(row_data):
            cell = table.cell(i, j)
            cell.text = cell_data
            cell.fill.solid()
            if i == 0:
                cell.fill.fore_color.rgb = title_color
                for para in cell.text_frame.paragraphs:
                    para.font.color.rgb = RGBColor(255, 255, 255)
                    para.font.bold = True
                    para.font.size = Pt(11)
            else:
                cell.fill.fore_color.rgb = RGBColor(255, 255, 255)
                for para in cell.text_frame.paragraphs:
                    para.font.size = Pt(10)
    
    # Summary
    summary_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(4.5), Inches(1.5))
    summary_frame = summary_box.text_frame
    summary_frame.text = "Summary:"
    p = summary_frame.add_paragraph()
    p.text = "• Predictions generated for 2,002 test records"
    p.font.bold = True
    p = summary_frame.add_paragraph()
    p.text = "• Average error: ~$60,173 (RMSE)"
    p = summary_frame.add_paragraph()
    p.text = "• Most predictions within 10-15% of actual values"
    p = summary_frame.add_paragraph()
    p.text = "• Model performs well across price range"
    p
    
    for para in summary_frame.paragraphs:
        para.font.size = Pt(16)
        para.space_after = Pt(6)
    
    # Image placeholder for predictions table (right side)
    img_placeholder = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.5), Inches(4.2), Inches(4), Inches(2.5))
    img_placeholder.fill.solid()
    img_placeholder.fill.fore_color.rgb = RGBColor(245, 245, 245)
    img_placeholder.line.color.rgb = RGBColor(200, 200, 200)
    img_placeholder.line.width = Pt(2)
    
    img_note = slide.shapes.add_textbox(Inches(5.5), Inches(5), Inches(4), Inches(1))
    img_note_frame = img_note.text_frame
    img_note_frame.text = "📸 Predictions Table Screenshot\n\nAdd screenshot of:\n• predictions_csv file\n• Excel/viewer showing predictions\n• Actual vs Predicted comparison"
    img_note_para = img_note_frame.paragraphs[0]
    img_note_para.font.size = Pt(12)
    img_note_para.font.italic = True
    img_note_para.font.color.rgb = RGBColor(128, 128, 128)
    img_note_para.alignment = PP_ALIGN.CENTER
    
    # ===== SLIDE 13: System Architecture =====
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "System Architecture - Docker Spark Cluster"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Architecture components
    arch_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(4.5), Inches(2.5))
    arch_frame = arch_box.text_frame
    arch_frame.text = "Docker Cluster Components:"
    p = arch_frame.add_paragraph()
    p.text = "• Spark Master: Coordinates jobs (Port 7077, 8080)"
    p.level = 1
    p = arch_frame.add_paragraph()
    p.text = "• Spark Worker 1: Executes tasks (Port 8081)"
    p.level = 1
    p = arch_frame.add_paragraph()
    p.text = "• Spark Worker 2: Executes tasks (Port 8082)"
    p.level = 1
    p = arch_frame.add_paragraph()
    p.text = "• Volume Mount: /app/data (project directory)"
    p.level = 1
    p = arch_frame.add_paragraph()
    p.text = "• Memory: 2GB driver, 2GB executor per worker"
    p.level = 1
    
    for para in arch_frame.paragraphs:
        para.font.size = Pt(16)
        para.space_after = Pt(4)
    
    # Data flow
    flow_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(2.5))
    flow_frame = flow_box.text_frame
    flow_frame.text = "Data Flow:"
    p = flow_frame.add_paragraph()
    p.text = "CSV File → Spark DataFrame → Filter/GroupBy/Aggregation → Feature Selection →"
    p.font.name = "Courier New"
    p.font.size = Pt(12)
    p = flow_frame.add_paragraph()
    p.text = "Feature Engineering → Vector Assembly → Linear Regression → Model Training →"
    p.font.name = "Courier New"
    p.font.size = Pt(12)
    p = flow_frame.add_paragraph()
    p.text = "Predictions → Evaluation → Output (Model, CSV, Parquet, Summary)"
    p.font.name = "Courier New"
    p.font.size = Pt(12)
    
    # Image placeholder for architecture diagram
    img_placeholder = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.5), Inches(1.3), Inches(4), Inches(2.5))
    img_placeholder.fill.solid()
    img_placeholder.fill.fore_color.rgb = RGBColor(245, 245, 245)
    img_placeholder.line.color.rgb = RGBColor(200, 200, 200)
    img_placeholder.line.width = Pt(2)
    
    img_note = slide.shapes.add_textbox(Inches(5.5), Inches(2), Inches(4), Inches(1.5))
    img_note_frame = img_note.text_frame
    img_note_frame.text = "📸 Architecture Diagram\n\nAdd diagram showing:\n• Docker containers\n• Spark cluster\n• Data flow\n• Volume mounts"
    img_note_para = img_note_frame.paragraphs[0]
    img_note_para.font.size = Pt(12)
    img_note_para.font.italic = True
    img_note_para.font.color.rgb = RGBColor(128, 128, 128)
    img_note_para.alignment = PP_ALIGN.CENTER
    
    # ===== SLIDE 14: Deployment & Output =====
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Deployment & Output Files"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Deployment info (left side)
    deploy_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(4.5), Inches(2.5))
    deploy_frame = deploy_box.text_frame
    deploy_frame.text = "Deployment Methods:"
    p = deploy_frame.add_paragraph()
    p.text = "• Local Execution: python3 test_housing_ml_local.py"
    p.level = 1
    p = deploy_frame.add_paragraph()
    p.text = "• Container Execution: ./test_housing_ml_container.sh"
    p.level = 1
    p = deploy_frame.add_paragraph()
    p.text = "• Spark Cluster: Master + 2 Workers (Docker)"
    p.level = 1
    p = deploy_frame.add_paragraph()
    p.text = "Output Files Generated:"
    p = deploy_frame.add_paragraph()
    p.text = "• model/ - Trained Linear Regression model"
    p.level = 1
    p = deploy_frame.add_paragraph()
    p.text = "• predictions_csv/ - Predictions in CSV format"
    p.level = 1
    p = deploy_frame.add_paragraph()
    p.text = "• predictions/ - Predictions in Parquet format"
    p.level = 1
    p = deploy_frame.add_paragraph()
    p.text = "• evaluation_summary.txt - Model metrics"
    p.level = 1
    p = deploy_frame.add_paragraph()
    p.text = "• selected_features.txt - Feature list"
    p.level = 1
    p = deploy_frame.add_paragraph()
    p.text = "• metrics.txt - Performance metrics"
    p.level = 1
    
    for para in deploy_frame.paragraphs:
        para.font.size = Pt(15)
        para.space_after = Pt(4)
    
    # Image placeholder for Docker/output (right side)
    img_placeholder = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.5), Inches(1.3), Inches(4), Inches(5))
    img_placeholder.fill.solid()
    img_placeholder.fill.fore_color.rgb = RGBColor(245, 245, 245)
    img_placeholder.line.color.rgb = RGBColor(200, 200, 200)
    img_placeholder.line.width = Pt(2)
    
    img_note = slide.shapes.add_textbox(Inches(5.5), Inches(2.5), Inches(4), Inches(2.5))
    img_note_frame = img_note.text_frame
    img_note_frame.text = "📸 Docker Containers & Output Files\n\nAdd screenshots of:\n• docker ps (running containers)\n• Output directory structure\n• evaluation_summary.txt\n• predictions CSV files\n• Spark Web UI"
    img_note_para = img_note_frame.paragraphs[0]
    img_note_para.font.size = Pt(12)
    img_note_para.font.italic = True
    img_note_para.font.color.rgb = RGBColor(128, 128, 128)
    img_note_para.alignment = PP_ALIGN.CENTER
    
    # ===== SLIDE 15: Key Achievements & Conclusion =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Key Achievements & Conclusion"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Technical Achievements:"
    p = tf.add_paragraph()
    p.text = "• Strong Model Performance: R² = 0.8150 (81.50% variance explained)"
    p.level = 1
    p.font.bold = True
    p.font.color.rgb = success_color
    p = tf.add_paragraph()
    p.text = "• Feature Selection: Correlation analysis (8 features from 22)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Data Operations: Filter, GroupBy, Aggregation on 50K+ records"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Distributed Computing: Apache Spark cluster (Docker)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Production-Ready: Model saved, predictions exported (CSV/Parquet)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Project Highlights:"
    p = tf.add_paragraph()
    p.text = "• Processed ~50,000 housing records efficiently"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• RMSE = $60,173 (reasonable for price range $427K-$1.38M)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Identified key price factors: sqft_living, grade, bedrooms"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Scalable solution ready for larger datasets"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Thank You! Questions?"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = title_color
    
    for para in tf.paragraphs:
        if para.font.size != Pt(28):
            para.font.size = Pt(20)
        para.space_after = Pt(6)
    
    return prs

def add_images_to_presentation(prs, image_dir="presentation_images"):
    """Add images to presentation slides if available."""
    
    # Check if image directory exists
    if not os.path.exists(image_dir):
        print(f"⚠️  Image directory '{image_dir}' not found. Skipping image addition.")
        return prs
    
    # Map of slide numbers to image files
    image_files = {
        3: "dataset_sample.png",  # Slide 3 - Dataset
        9: "code_execution.png",  # Slide 9 - Code execution
        10: "evaluation_summary.png",  # Slide 10 - Results
        11: "predictions_sample.png",  # Slide 11 - Predictions
        12: "architecture_diagram.png",  # Slide 12 - Architecture
        13: "docker_containers.png",  # Slide 13 - Docker
    }
    
    # Try to add images
    for slide_num, img_file in image_files.items():
        img_path = os.path.join(image_dir, img_file)
        if os.path.exists(img_path):
            try:
                slide = prs.slides[slide_num - 1]  # 0-indexed
                # Find placeholder shape and replace with image
                for shape in slide.shapes:
                    if hasattr(shape, 'text') and '📸' in shape.text:
                        # Get position and size from placeholder
                        left = shape.left
                        top = shape.top
                        width = shape.width
                        height = shape.height
                        # Remove placeholder
                        sp = shape._element
                        sp.getparent().remove(sp)
                        # Add image
                        slide.shapes.add_picture(img_path, left, top, width, height)
                        print(f"✅ Added image to slide {slide_num}: {img_file}")
                        break
            except Exception as e:
                print(f"⚠️  Could not add image to slide {slide_num}: {e}")
        else:
            print(f"ℹ️  Image not found for slide {slide_num}: {img_file} (will use placeholder)")
    
    return prs

if __name__ == "__main__":
    print("=" * 80)
    print("GENERATING HOUSING PRICE PREDICTION PRESENTATION")
    print("=" * 80)
    
    # Create presentation
    print("\n[1] Creating presentation structure (15 slides)...")
    prs = create_presentation()
    print("   ✅ Presentation structure created")
    
    # Try to add images
    print("\n[2] Adding images (if available)...")
    image_dir = os.path.join(os.path.dirname(__file__), "..", "presentation_images")
    prs = add_images_to_presentation(prs, image_dir)
    print("   ✅ Image placeholders added")
    
    # Save presentation
    output_file = "Housing_Price_Prediction_Presentation.pptx"
    output_path = os.path.join(os.path.dirname(__file__), output_file)
    print(f"\n[3] Saving presentation to: {output_path}")
    prs.save(output_path)
    print("   ✅ Presentation saved!")
    
    print("\n" + "=" * 80)
    print("PRESENTATION GENERATED SUCCESSFULLY!")
    print("=" * 80)
    print(f"\n📊 File: {output_file}")
    print(f"📏 Slides: 15")
    print(f"✅ Status: Ready (images need to be added manually)")
    print("\n📸 Next Steps:")
    print("   1. Open the presentation in PowerPoint")
    print("   2. Add screenshots to slides with 📸 placeholders")
    print("   3. Remove placeholder text after adding images")
    print("   4. Review and customize content as needed")
    print("\n" + "=" * 80)










