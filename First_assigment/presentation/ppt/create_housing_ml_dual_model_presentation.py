#!/usr/bin/env python3
"""
Generate Comprehensive PowerPoint Presentation for Housing Price Prediction
Dual-Model Approach: Linear Regression + Random Forest
15 slides with code, results, comparisons, and visuals
Requires: pip install python-pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
import os
from datetime import datetime

def safe_set_color(para, color):
    """Safely set paragraph font color."""
    try:
        para.font.color.rgb = color
    except (AttributeError, TypeError):
        try:
            para.font.color = color
        except:
            pass

def create_presentation():
    """Create comprehensive PowerPoint presentation for Housing Price Prediction (15 slides)."""
    
    # Create presentation object
    prs = Presentation()
    
    # Set slide dimensions (16:9 aspect ratio)
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Define professional color scheme
    title_color = RGBColor(31, 78, 121)  # Dark blue
    subtitle_color = RGBColor(68, 114, 196)  # Blue
    text_color = RGBColor(0, 0, 0)  # Black
    accent_color = RGBColor(237, 125, 49)  # Orange
    success_color = RGBColor(0, 128, 0)  # Green
    highlight_color = RGBColor(255, 87, 34)  # Red-orange
    
    # ===== SLIDE 1: Title Slide =====
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(240, 248, 255)  # Light blue background
    
    # Add decorative shape
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(0.5), Inches(9), Inches(6.5))
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(255, 255, 255)
    shape.line.color.rgb = title_color
    shape.line.width = Pt(3)
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(1.2))
    title_frame = title_box.text_frame
    title_frame.text = "Housing Price Prediction"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(48)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    title_para.alignment = PP_ALIGN.CENTER
    
    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(2.8), Inches(8), Inches(1))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "Dual-Model Approach: Linear Regression vs Random Forest"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = Pt(28)
    subtitle_para.font.color.rgb = subtitle_color
    subtitle_para.alignment = PP_ALIGN.CENTER
    
    tech_box = slide.shapes.add_textbox(Inches(1), Inches(4), Inches(8), Inches(0.8))
    tech_frame = tech_box.text_frame
    tech_frame.text = "Apache Spark MLlib | PySpark | Docker | Feature Engineering"
    tech_para = tech_frame.paragraphs[0]
    tech_para.font.size = Pt(20)
    tech_para.font.color.rgb = accent_color
    tech_para.alignment = PP_ALIGN.CENTER
    
    info_box = slide.shapes.add_textbox(Inches(1), Inches(5.2), Inches(8), Inches(1.5))
    info_frame = info_box.text_frame
    info_frame.text = "Machine Learning Project\n\nCourse: Big Data Analytics\nStudent: [Your Name]\nDate: " + datetime.now().strftime("%B %Y")
    info_para = info_frame.paragraphs[0]
    info_para.font.size = Pt(18)
    info_para.font.color.rgb = text_color
    info_para.alignment = PP_ALIGN.CENTER
    
    # ===== SLIDE 2: Problem Statement & Objectives =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Problem Statement & Objectives"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Business Challenge:"
    p = tf.add_paragraph()
    p.text = "• Predict housing prices accurately for real estate market analysis"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Handle large-scale datasets (~50,000+ records) efficiently"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Compare multiple ML models to find the best approach"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\nProject Objectives:"
    p = tf.add_paragraph()
    p.text = "• Implement Linear Regression and Random Forest models"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Apply feature engineering to improve accuracy"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Compare model performance comprehensively"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Deploy on both local and Docker container environments"
    p.level = 1
    
    for para in tf.paragraphs:
        if para.font.size is None:
            para.font.size = Pt(18)
        if para.font.color is None:
            para.font.color.rgb = text_color
        elif not hasattr(para.font.color, 'rgb'):
            para.font.color.rgb = text_color
    
    # ===== SLIDE 3: Dataset Overview =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Dataset Overview"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Dataset Characteristics:"
    p = tf.add_paragraph()
    p.text = "• Size: ~50,000 housing records"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Features: 22 attributes (numeric & categorical)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Target Variable: Price (continuous)"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\nKey Features:"
    p = tf.add_paragraph()
    p.text = "• Property: bedrooms, bathrooms, sqft_living, sqft_lot, floors"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Location: lat, long, zipcode, city, neighborhood"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Quality: grade, condition, view, waterfront"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Temporal: yr_built, yr_renovated"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\n📸 Image: Dataset Sample Screenshot"
    p.font.color.rgb = accent_color
    p.font.italic = True
    
    for para in tf.paragraphs:
        if para.font.size is None:
            para.font.size = Pt(18)
        if para.font.color is None:
            para.font.color.rgb = text_color
        elif not hasattr(para.font.color, 'rgb'):
            para.font.color.rgb = text_color
    
    # ===== SLIDE 4: Methodology - ML Pipeline =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Methodology - ML Pipeline"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "7-Stage ML Pipeline:"
    p = tf.add_paragraph()
    p.text = "1. Data Loading & Exploration"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "2. Data Filtering Operations"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "3. GroupBy & Aggregation"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "4. Feature Selection (Correlation Analysis)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "5. Feature Engineering (5 new features)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "6. Model Training (Linear Regression + Random Forest)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "7. Model Comparison & Evaluation"
    p.level = 1
    
    for para in tf.paragraphs:
        if para.font.size is None:
            para.font.size = Pt(20)
        if para.font.color is None:
            para.font.color.rgb = text_color
        elif not hasattr(para.font.color, 'rgb'):
            para.font.color.rgb = text_color
    
    # ===== SLIDE 5: Feature Engineering =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Feature Engineering"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Created 5 Engineered Features:"
    p = tf.add_paragraph()
    p.text = "1. price_per_sqft = price / sqft_living"
    p.level = 1
    p.font.name = "Courier New"
    p = tf.add_paragraph()
    p.text = "2. total_rooms = bedrooms + bathrooms"
    p.level = 1
    p.font.name = "Courier New"
    p = tf.add_paragraph()
    p.text = "3. living_area_ratio = sqft_above / sqft_living"
    p.level = 1
    p.font.name = "Courier New"
    p = tf.add_paragraph()
    p.text = "4. property_age = 2015 - yr_built"
    p.level = 1
    p.font.name = "Courier New"
    p = tf.add_paragraph()
    p.text = "5. grade_per_sqft = grade / sqft_living"
    p.level = 1
    p.font.name = "Courier New"
    
    p = tf.add_paragraph()
    p.text = "\nBenefits:"
    p = tf.add_paragraph()
    p.text = "• Captures non-linear relationships"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Improves model accuracy significantly"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Reduces feature dimensionality"
    p.level = 1
    
    for para in tf.paragraphs:
        if para.font.size is None:
            para.font.size = Pt(18)
        if para.font.color is None:
            para.font.color.rgb = text_color
        elif not hasattr(para.font.color, 'rgb'):
            para.font.color.rgb = text_color
    
    # ===== SLIDE 6: Code Implementation - Feature Engineering =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Code Implementation - Feature Engineering"
    title.text_frame.paragraphs[0].font.size = Pt(36)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "# Feature Engineering Example"
    tf.paragraphs[0].font.name = "Courier New"
    tf.paragraphs[0].font.size = Pt(14)
    tf.paragraphs[0].font.color.rgb = text_color
    
    code_snippet = """
# Price per square foot
df = df.withColumn("price_per_sqft", 
    col("price") / col("sqft_living"))

# Total rooms
df = df.withColumn("total_rooms", 
    col("bedrooms") + col("bathrooms"))

# Living area ratio
df = df.withColumn("living_area_ratio",
    col("sqft_above") / col("sqft_living"))

# Property age
df = df.withColumn("property_age",
    (2015 - col("yr_built")).cast(DoubleType()))

# Grade per square foot
df = df.withColumn("grade_per_sqft",
    col("grade") / col("sqft_living"))
"""
    
    p = tf.add_paragraph()
    p.text = code_snippet
    p.font.name = "Courier New"
    p.font.size = Pt(12)
    p.font.color.rgb = RGBColor(0, 100, 0)
    
    # ===== SLIDE 7: Model Architecture - Linear Regression =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Model Architecture - Linear Regression"
    title.text_frame.paragraphs[0].font.size = Pt(36)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Linear Regression Configuration:"
    p = tf.add_paragraph()
    p.text = "• Algorithm: Elastic Net Regularization"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Max Iterations: 10"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Regularization Parameter (λ): 0.1"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Elastic Net Parameter (α): 0.5"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Feature Standardization: Yes (StandardScaler)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Train/Test Split: 80/20"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\nFormula: y = β₀ + β₁x₁ + β₂x₂ + ... + βₙxₙ"
    p.font.name = "Courier New"
    p.font.size = Pt(20)
    p.font.color.rgb = accent_color
    
    for para in tf.paragraphs:
        if para.font.size is None or para.font.size < Pt(18):
            para.font.size = Pt(18)
        try:
            if para.font.color is None or not hasattr(para.font.color, 'rgb'):
                para.font.color.rgb = text_color
        except:
            para.font.color.rgb = text_color
    
    # ===== SLIDE 8: Model Architecture - Random Forest =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Model Architecture - Random Forest"
    title.text_frame.paragraphs[0].font.size = Pt(36)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Random Forest Configuration:"
    p = tf.add_paragraph()
    p.text = "• Number of Trees: 50"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Max Depth: 10"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Max Bins: 32"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Min Instances per Node: 5"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Subsampling Rate: 0.8 (80% per tree)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Train/Test Split: 80/20 (same as LR)"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\nAdvantages:"
    p = tf.add_paragraph()
    p.text = "• Handles non-linear relationships"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Robust to outliers"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Provides feature importance"
    p.level = 1
    
    for para in tf.paragraphs:
        if para.font.size is None:
            para.font.size = Pt(18)
        if para.font.color is None:
            para.font.color.rgb = text_color
        elif not hasattr(para.font.color, 'rgb'):
            para.font.color.rgb = text_color
    
    # ===== SLIDE 9: Code Implementation - Model Training =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Code Implementation - Model Training"
    title.text_frame.paragraphs[0].font.size = Pt(36)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "# Linear Regression Training"
    tf.paragraphs[0].font.name = "Courier New"
    tf.paragraphs[0].font.size = Pt(14)
    
    code1 = """
lr = LinearRegression(
    featuresCol="scaled_features",
    labelCol="label",
    maxIter=10,
    regParam=0.1,
    elasticNetParam=0.5
)
lr_model = lr.fit(train_df)
"""
    
    p = tf.add_paragraph()
    p.text = code1
    p.font.name = "Courier New"
    p.font.size = Pt(11)
    p.font.color.rgb = RGBColor(0, 100, 0)
    
    p = tf.add_paragraph()
    p.text = "\n# Random Forest Training"
    p.font.name = "Courier New"
    p.font.size = Pt(14)
    
    code2 = """
rf = RandomForestRegressor(
    featuresCol="features",
    labelCol="label",
    numTrees=50,
    maxDepth=10,
    seed=42
)
rf_model = rf.fit(train_df)
"""
    
    p = tf.add_paragraph()
    p.text = code2
    p.font.name = "Courier New"
    p.font.size = Pt(11)
    p.font.color.rgb = RGBColor(0, 100, 0)
    
    # ===== SLIDE 10: Results - Linear Regression Performance =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Results - Linear Regression Performance"
    title.text_frame.paragraphs[0].font.size = Pt(36)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Training Metrics:"
    p = tf.add_paragraph()
    p.text = "• Training RMSE: $52,287.28"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Training R²: 0.8675 (86.75%)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Training MAE: $41,982.79"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\nTest Metrics:"
    p = tf.add_paragraph()
    p.text = "• Test RMSE: $51,233.80"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Test R²: 0.8621 (86.21%)"
    p.level = 1
    p.font.color.rgb = success_color
    p = tf.add_paragraph()
    p.text = "• Test MAE: $41,011.01"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\n📸 Image: Linear Regression Evaluation Summary"
    p.font.color.rgb = accent_color
    p.font.italic = True
    
    for para in tf.paragraphs:
        if para.font.size is None:
            para.font.size = Pt(20)
        try:
            if para.font.color is None:
                safe_set_color(para, text_color)
            elif not hasattr(para.font.color, 'rgb'):
                safe_set_color(para, text_color)
        except:
            safe_set_color(para, text_color)
    
    # ===== SLIDE 11: Results - Random Forest Performance =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Results - Random Forest Performance"
    title.text_frame.paragraphs[0].font.size = Pt(36)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Training Metrics:"
    p = tf.add_paragraph()
    p.text = "• Training RMSE: $25,997.47"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Training R²: 0.9658 (96.58%)"
    p.level = 1
    p.font.color.rgb = success_color
    p = tf.add_paragraph()
    p.text = "• Training MAE: $18,549.50"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\nTest Metrics:"
    p = tf.add_paragraph()
    p.text = "• Test RMSE: $31,099.17"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Test R²: 0.9507 (95.07%)"
    p.level = 1
    p.font.color.rgb = success_color
    p.font.bold = True
    p = tf.add_paragraph()
    p.text = "• Test MAE: $21,021.53"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\nTop Features by Importance:"
    p = tf.add_paragraph()
    p.text = "1. sqft_above (35.06%)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "2. sqft_living (29.09%)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "3. price_per_sqft (16.09%)"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\n📸 Image: Random Forest Evaluation Summary"
    p.font.color.rgb = accent_color
    p.font.italic = True
    
    for para in tf.paragraphs:
        if para.font.size is None:
            para.font.size = Pt(18)
        if para.font.color is None:
            para.font.color.rgb = text_color
        elif not hasattr(para.font.color, 'rgb'):
            para.font.color.rgb = text_color
    
    # ===== SLIDE 12: Model Comparison =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Model Comparison - Winner Analysis"
    title.text_frame.paragraphs[0].font.size = Pt(36)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Performance Comparison:"
    
    # Create comparison table
    p = tf.add_paragraph()
    p.text = "\nMetric              Linear Regression    Random Forest    Winner"
    p.font.name = "Courier New"
    p.font.size = Pt(16)
    p.font.bold = True
    
    p = tf.add_paragraph()
    p.text = "Test RMSE           $51,233.80          $31,099.17      🏆 RF (39.30% better)"
    p.font.name = "Courier New"
    p.font.size = Pt(14)
    
    p = tf.add_paragraph()
    p.text = "Test R²             0.8621 (86.21%)     0.9507 (95.07%)  🏆 RF (8.86% better)"
    p.font.name = "Courier New"
    p.font.size = Pt(14)
    p.font.color.rgb = success_color
    
    p = tf.add_paragraph()
    p.text = "Test MAE            $41,011.01          $21,021.53      🏆 RF (48.74% better)"
    p.font.name = "Courier New"
    p.font.size = Pt(14)
    
    p = tf.add_paragraph()
    p.text = "\n🏆 Overall Winner: Random Forest"
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = success_color
    
    p = tf.add_paragraph()
    p.text = "Score: Linear Regression: 0, Random Forest: 3"
    p.font.size = Pt(18)
    
    p = tf.add_paragraph()
    p.text = "\n📸 Image: Model Comparison Chart"
    p.font.color.rgb = accent_color
    p.font.italic = True
    
    # ===== SLIDE 13: System Architecture & Deployment =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "System Architecture & Deployment"
    title.text_frame.paragraphs[0].font.size = Pt(36)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Docker Cluster Architecture:"
    p = tf.add_paragraph()
    p.text = "• Spark Master: 1 node (port 7077, UI: 8080)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Spark Workers: 2 nodes (4GB memory, 4 cores each)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Hadoop NameNode & DataNode"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Resource Manager & Node Manager"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\nDeployment Methods:"
    p = tf.add_paragraph()
    p.text = "✅ Local Mode: Single machine execution"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Docker Mode: Distributed cluster execution"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\n📸 Image: Docker Containers & Architecture Diagram"
    p.font.color.rgb = accent_color
    p.font.italic = True
    
    for para in tf.paragraphs:
        if para.font.size is None:
            para.font.size = Pt(18)
        if para.font.color is None:
            para.font.color.rgb = text_color
        elif not hasattr(para.font.color, 'rgb'):
            para.font.color.rgb = text_color
    
    # ===== SLIDE 14: Outputs & Results =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Outputs & Generated Results"
    title.text_frame.paragraphs[0].font.size = Pt(36)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Generated Outputs:"
    p = tf.add_paragraph()
    p.text = "📁 Linear Regression:"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "  • Model file, metrics, evaluation summary"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "  • Predictions (CSV & Parquet)"
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = "📁 Random Forest:"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "  • Model file, metrics, evaluation summary"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "  • Predictions (CSV & Parquet)"
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = "📁 Comparison:"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "  • model_comparison.txt (detailed report)"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "  • model_comparison.json (machine-readable)"
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = "\n📸 Image: Output Directory Structure & Sample Predictions"
    p.font.color.rgb = accent_color
    p.font.italic = True
    
    for para in tf.paragraphs:
        if para.font.size is None:
            para.font.size = Pt(18)
        if para.font.color is None:
            para.font.color.rgb = text_color
        elif not hasattr(para.font.color, 'rgb'):
            para.font.color.rgb = text_color
    
    # ===== SLIDE 15: Key Achievements & Conclusion =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Key Achievements & Conclusion"
    title.text_frame.paragraphs[0].font.size = Pt(36)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Technical Achievements:"
    p = tf.add_paragraph()
    p.text = "✅ Dual-model implementation (Linear Regression + Random Forest)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Feature engineering (5 new features created)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Comprehensive model comparison with 3 metrics"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Distributed computing with Spark cluster"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Docker containerization for scalability"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\nKey Results:"
    p = tf.add_paragraph()
    p.text = "🏆 Random Forest: R² = 0.9507 (95.07% variance explained)"
    p.level = 1
    p.font.color.rgb = success_color
    p.font.bold = True
    p = tf.add_paragraph()
    p.text = "📊 39.30% improvement in RMSE over Linear Regression"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "📈 48.74% improvement in MAE"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\nThank You!"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = title_color
    p.alignment = PP_ALIGN.CENTER
    
    for para in tf.paragraphs:
        if para.font.size is None:
            para.font.size = Pt(20)
        try:
            if para.font.color is None:
                safe_set_color(para, text_color)
            elif not hasattr(para.font.color, 'rgb'):
                safe_set_color(para, text_color)
        except:
            safe_set_color(para, text_color)
    
    # Save presentation
    output_path = os.path.join(os.path.dirname(__file__), "Housing_Price_Prediction_Dual_Model_Presentation.pptx")
    prs.save(output_path)
    print(f"✅ Presentation created successfully!")
    print(f"📁 Location: {output_path}")
    print(f"📊 Total slides: {len(prs.slides)}")
    return output_path

if __name__ == "__main__":
    try:
        output_path = create_presentation()
        print(f"\n🎉 Presentation ready for review!")
        print(f"💡 Next steps:")
        print(f"   1. Open the presentation in PowerPoint")
        print(f"   2. Add screenshots/images where marked with 📸")
        print(f"   3. Update student name on Slide 1")
        print(f"   4. Review and customize as needed")
    except Exception as e:
        print(f"❌ Error creating presentation: {str(e)}")
        import traceback
        traceback.print_exc()

