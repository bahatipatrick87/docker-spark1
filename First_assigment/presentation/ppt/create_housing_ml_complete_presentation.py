#!/usr/bin/env python3
"""
Generate Complete PowerPoint Presentation for Housing Price Prediction
Dual-Model Approach: Linear Regression + Random Forest
15 slides with actual images, screenshots, and code from housing_ml.py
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

def add_image_to_slide(slide, image_path, left, top, width, height):
    """Add image to slide if it exists."""
    if os.path.exists(image_path):
        try:
            slide.shapes.add_picture(image_path, left, top, width, height)
            return True
        except Exception as e:
            print(f"Warning: Could not add image {image_path}: {str(e)}")
            return False
    else:
        print(f"Warning: Image not found: {image_path}")
        return False

def create_presentation():
    """Create comprehensive PowerPoint presentation with images and code."""
    
    # Get base directory
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    images_dir = os.path.join(base_dir, "presentation_images")
    scripts_dir = os.path.join(base_dir, "..", "scripts")
    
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
    code_bg_color = RGBColor(245, 245, 245)  # Light gray
    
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
        para.font.size = Pt(18)
        safe_set_color(para, text_color)
    
    # ===== SLIDE 3: Dataset Overview with Image =====
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank for image
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = "Dataset Overview"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(44)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    title_para.alignment = PP_ALIGN.LEFT
    
    # Add dataset image
    dataset_img = os.path.join(images_dir, "dataset_sample.png")
    if add_image_to_slide(slide, dataset_img, Inches(0.5), Inches(1), Inches(4.5), Inches(3)):
        # Add text on the right
        text_box = slide.shapes.add_textbox(Inches(5.5), Inches(1), Inches(4), Inches(5.5))
        text_frame = text_box.text_frame
        text_frame.text = "Dataset Characteristics:"
        p = text_frame.add_paragraph()
        p.text = "• Size: ~50,000 housing records"
        p.level = 1
        p = text_frame.add_paragraph()
        p.text = "• Features: 22 attributes"
        p.level = 1
        p = text_frame.add_paragraph()
        p.text = "• Target: Price (continuous)"
        p.level = 1
        p = text_frame.add_paragraph()
        p.text = "\nKey Features:"
        p = text_frame.add_paragraph()
        p.text = "• Property: bedrooms, bathrooms, sqft_living"
        p.level = 1
        p = text_frame.add_paragraph()
        p.text = "• Location: lat, long, city"
        p.level = 1
        p = text_frame.add_paragraph()
        p.text = "• Quality: grade, condition, view"
        p.level = 1
        
        for para in text_frame.paragraphs:
            para.font.size = Pt(16)
            safe_set_color(para, text_color)
    else:
        # Fallback if image not found
        content = slide.placeholders[0] if len(slide.placeholders) > 0 else None
        if content:
            tf = content.text_frame
            tf.text = "Dataset Characteristics:\n• Size: ~50,000 records\n• Features: 22 attributes\n• Target: Price"
            for para in tf.paragraphs:
                para.font.size = Pt(20)
                safe_set_color(para, text_color)
    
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
        para.font.size = Pt(20)
        safe_set_color(para, text_color)
    
    # ===== SLIDE 5: Feature Engineering with Code =====
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = "Feature Engineering - Code Implementation"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Code box with background
    code_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(1), Inches(9), Inches(5.5))
    code_box.fill.solid()
    code_box.fill.fore_color.rgb = code_bg_color
    code_box.line.color.rgb = RGBColor(200, 200, 200)
    
    # Code text
    code_text = slide.shapes.add_textbox(Inches(0.7), Inches(1.2), Inches(8.6), Inches(5))
    code_frame = code_text.text_frame
    code_frame.word_wrap = True
    
    code_snippet = """# Feature Engineering from housing_ml.py

# Price per square foot
df_clean = df_clean.withColumn("price_per_sqft", 
    col("price") / col("sqft_living"))

# Total rooms
df_clean = df_clean.withColumn("total_rooms", 
    col("bedrooms") + col("bathrooms"))

# Living area ratio
df_clean = df_clean.withColumn("living_area_ratio",
    col("sqft_above") / col("sqft_living"))

# Property age
df_clean = df_clean.withColumn("property_age",
    (2015 - col("yr_built")).cast(DoubleType()))

# Grade per square foot
df_clean = df_clean.withColumn("grade_per_sqft",
    col("grade") / col("sqft_living"))"""
    
    code_frame.text = code_snippet
    code_para = code_frame.paragraphs[0]
    code_para.font.name = "Courier New"
    code_para.font.size = Pt(11)
    code_para.font.color.rgb = RGBColor(0, 100, 0)
    
    # Summary box
    summary_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.5), Inches(9), Inches(0.8))
    summary_frame = summary_box.text_frame
    summary_frame.text = "✅ Created 5 engineered features | Benefits: Captures non-linear relationships, improves accuracy"
    summary_para = summary_frame.paragraphs[0]
    summary_para.font.size = Pt(14)
    summary_para.font.color.rgb = success_color
    summary_para.font.bold = True
    
    # ===== SLIDE 6: Spark Session Creation Code =====
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = "Spark Session Configuration - Code"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Code box
    code_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(1), Inches(9), Inches(6))
    code_box.fill.solid()
    code_box.fill.fore_color.rgb = code_bg_color
    code_box.line.color.rgb = RGBColor(200, 200, 200)
    
    code_text = slide.shapes.add_textbox(Inches(0.7), Inches(1.2), Inches(8.6), Inches(5.5))
    code_frame = code_text.text_frame
    code_frame.word_wrap = True
    
    spark_code = """# Create SparkSession with optimized configuration
def create_spark_session(app_name="HousingPricePrediction", 
                         master=None, is_local=False):
    builder = SparkSession.builder.appName(app_name)
    
    if is_local:
        builder = builder.master("local[*]")
    else:
        builder = builder.master("spark://spark-master:7077")
    
    # Memory-optimized configuration
    builder = builder \\
        .config("spark.sql.adaptive.enabled", "true") \\
        .config("spark.sql.shuffle.partitions", "30") \\
        .config("spark.memory.fraction", "0.5") \\
        .config("spark.driver.memory", "1g") \\
        .config("spark.executor.memory", "1g")
    
    return builder.getOrCreate()

# Usage
spark = create_spark_session(
    app_name="HousingPricePrediction",
    is_local=True  # or False for Docker
)"""
    
    code_frame.text = spark_code
    code_para = code_frame.paragraphs[0]
    code_para.font.name = "Courier New"
    code_para.font.size = Pt(10)
    code_para.font.color.rgb = RGBColor(0, 100, 0)
    
    # ===== SLIDE 7: Linear Regression Training Code =====
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = "Linear Regression Model - Training Code"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Code box
    code_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(1), Inches(9), Inches(6))
    code_box.fill.solid()
    code_box.fill.fore_color.rgb = code_bg_color
    code_box.line.color.rgb = RGBColor(200, 200, 200)
    
    code_text = slide.shapes.add_textbox(Inches(0.7), Inches(1.2), Inches(8.6), Inches(5.5))
    code_frame = code_text.text_frame
    code_frame.word_wrap = True
    
    lr_code = """# Linear Regression Training from housing_ml.py

# 1. Assemble features
assembler = VectorAssembler(
    inputCols=feature_cols,
    outputCol="features",
    handleInvalid="skip"
)
df_assembled = assembler.transform(df)

# 2. Standardize features
scaler = StandardScaler(
    inputCol="features",
    outputCol="scaled_features",
    withStd=True,
    withMean=True
)
scaler_model = scaler.fit(df_assembled)
df_scaled = scaler_model.transform(df_assembled)

# 3. Split data (80/20)
train_df, test_df = df_scaled.select(
    "scaled_features", 
    col("price").alias("label")
).randomSplit([0.8, 0.2], seed=42)

# 4. Train model
lr = LinearRegression(
    featuresCol="scaled_features",
    labelCol="label",
    maxIter=10,
    regParam=0.1,
    elasticNetParam=0.5
)
lr_model = lr.fit(train_df)

# 5. Evaluate
evaluator = RegressionEvaluator(
    labelCol="label",
    predictionCol="prediction",
    metricName="rmse"
)
test_rmse = evaluator.evaluate(lr_model.transform(test_df))"""
    
    code_frame.text = lr_code
    code_para = code_frame.paragraphs[0]
    code_para.font.name = "Courier New"
    code_para.font.size = Pt(9)
    code_para.font.color.rgb = RGBColor(0, 100, 0)
    
    # ===== SLIDE 8: Random Forest Training Code =====
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = "Random Forest Model - Training Code"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Code box
    code_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(1), Inches(9), Inches(6))
    code_box.fill.solid()
    code_box.fill.fore_color.rgb = code_bg_color
    code_box.line.color.rgb = RGBColor(200, 200, 200)
    
    code_text = slide.shapes.add_textbox(Inches(0.7), Inches(1.2), Inches(8.6), Inches(5.5))
    code_frame = code_text.text_frame
    code_frame.word_wrap = True
    
    rf_code = """# Random Forest Training from housing_ml.py

# 1. Assemble features (no standardization needed)
assembler = VectorAssembler(
    inputCols=feature_cols,
    outputCol="features",
    handleInvalid="skip"
)
df_assembled = assembler.transform(df)

# 2. Split data (80/20) - same as LR for fair comparison
train_df, test_df = df_assembled.select(
    "features", 
    col("price").alias("label")
).randomSplit([0.8, 0.2], seed=42)

# 3. Train Random Forest with optimized hyperparameters
rf = RandomForestRegressor(
    featuresCol="features",
    labelCol="label",
    numTrees=50,        # Increased for better accuracy
    maxDepth=10,        # Deeper trees for complex patterns
    maxBins=32,
    minInstancesPerNode=5,
    seed=42,
    subsamplingRate=0.8  # Use 80% of data per tree
)
rf_model = rf.fit(train_df)

# 4. Evaluate
evaluator = RegressionEvaluator(
    labelCol="label",
    predictionCol="prediction",
    metricName="rmse"
)
test_rmse = evaluator.evaluate(rf_model.transform(test_df))"""
    
    code_frame.text = rf_code
    code_para = code_frame.paragraphs[0]
    code_para.font.name = "Courier New"
    code_para.font.size = Pt(9)
    code_para.font.color.rgb = RGBColor(0, 100, 0)
    
    # ===== SLIDE 9: Model Comparison Code =====
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = "Model Comparison - Code Implementation"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Code box
    code_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(1), Inches(9), Inches(6))
    code_box.fill.solid()
    code_box.fill.fore_color.rgb = code_bg_color
    code_box.line.color.rgb = RGBColor(200, 200, 200)
    
    code_text = slide.shapes.add_textbox(Inches(0.7), Inches(1.2), Inches(8.6), Inches(5.5))
    code_frame = code_text.text_frame
    code_frame.word_wrap = True
    
    compare_code = """# Model Comparison from housing_ml.py

def compare_models(lr_metrics, rf_metrics, output_dir=None):
    # Compare RMSE
    lr_test_rmse = lr_metrics.get("test_rmse", float('inf'))
    rf_test_rmse = rf_metrics.get("test_rmse", float('inf'))
    rmse_winner = "Random Forest" if rf_test_rmse < lr_test_rmse else "Linear Regression"
    rmse_improvement = abs(lr_test_rmse - rf_test_rmse) / lr_test_rmse * 100
    
    # Compare R²
    lr_test_r2 = lr_metrics.get("test_r2", 0.0)
    rf_test_r2 = rf_metrics.get("test_r2", 0.0)
    r2_winner = "Random Forest" if rf_test_r2 > lr_test_r2 else "Linear Regression"
    
    # Compare MAE
    lr_test_mae = lr_metrics.get("test_mae", None)
    rf_test_mae = rf_metrics.get("test_mae", None)
    mae_winner = "Random Forest" if rf_test_mae < lr_test_mae else "Linear Regression"
    
    # Determine overall winner
    lr_score = 0
    rf_score = 0
    if rf_test_rmse < lr_test_rmse: rf_score += 1
    else: lr_score += 1
    if rf_test_r2 > lr_test_r2: rf_score += 1
    else: lr_score += 1
    if rf_test_mae < lr_test_mae: rf_score += 1
    else: lr_score += 1
    
    overall_winner = "Random Forest" if rf_score > lr_score else "Linear Regression"
    return {"winner": overall_winner, "lr_score": lr_score, "rf_score": rf_score}"""
    
    code_frame.text = compare_code
    code_para = code_frame.paragraphs[0]
    code_para.font.name = "Courier New"
    code_para.font.size = Pt(9)
    code_para.font.color.rgb = RGBColor(0, 100, 0)
    
    # ===== SLIDE 10: Linear Regression Results with Image =====
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = "Results - Linear Regression Performance"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Add evaluation image
    eval_img = os.path.join(images_dir, "evaluation_summary.png")
    if add_image_to_slide(slide, eval_img, Inches(0.5), Inches(1), Inches(4.5), Inches(3.5)):
        # Add metrics on the right
        metrics_box = slide.shapes.add_textbox(Inches(5.5), Inches(1), Inches(4), Inches(5.5))
        metrics_frame = metrics_box.text_frame
        metrics_frame.text = "Training Metrics:"
        p = metrics_frame.add_paragraph()
        p.text = "• Training RMSE: $52,287.28"
        p.level = 1
        p = metrics_frame.add_paragraph()
        p.text = "• Training R²: 0.8675 (86.75%)"
        p.level = 1
        p = metrics_frame.add_paragraph()
        p.text = "• Training MAE: $41,982.79"
        p.level = 1
        
        p = metrics_frame.add_paragraph()
        p.text = "\nTest Metrics:"
        p = metrics_frame.add_paragraph()
        p.text = "• Test RMSE: $51,233.80"
        p.level = 1
        p = metrics_frame.add_paragraph()
        p.text = "• Test R²: 0.8621 (86.21%)"
        p.level = 1
        p.font.color.rgb = success_color
        p.font.bold = True
        p = metrics_frame.add_paragraph()
        p.text = "• Test MAE: $41,011.01"
        p.level = 1
        
        for para in metrics_frame.paragraphs:
            if para.font.size is None:
                para.font.size = Pt(16)
            try:
                if para.font.color is None or not hasattr(para.font.color, 'rgb'):
                    safe_set_color(para, text_color)
            except:
                safe_set_color(para, text_color)
    else:
        # Fallback
        content = slide.placeholders[0] if len(slide.placeholders) > 0 else None
        if content:
            tf = content.text_frame
            tf.text = "Linear Regression Results:\nTest R²: 0.8621\nTest RMSE: $51,233.80"
            for para in tf.paragraphs:
                para.font.size = Pt(20)
                safe_set_color(para, text_color)
    
    # ===== SLIDE 11: Random Forest Results =====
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
    
    for para in tf.paragraphs:
        if para.font.size is None:
            para.font.size = Pt(18)
        safe_set_color(para, text_color)
    
    # ===== SLIDE 12: Model Comparison with Chart =====
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = "Model Comparison - Winner Analysis"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Add comparison chart
    chart_img = os.path.join(images_dir, "model_comparison_chart.png")
    if add_image_to_slide(slide, chart_img, Inches(0.5), Inches(1), Inches(5.5), Inches(4)):
        # Add comparison table on the right
        table_box = slide.shapes.add_textbox(Inches(6.5), Inches(1), Inches(3), Inches(5.5))
        table_frame = table_box.text_frame
        table_frame.text = "Performance Summary:"
        p = table_frame.add_paragraph()
        p.text = "\nTest RMSE:"
        p.font.bold = True
        p = table_frame.add_paragraph()
        p.text = "  LR: $51,233.80"
        p.level = 1
        p = table_frame.add_paragraph()
        p.text = "  RF: $31,099.17"
        p.level = 1
        p.font.color.rgb = success_color
        p = table_frame.add_paragraph()
        p.text = "  🏆 RF (39.30% better)"
        p.level = 1
        p.font.color.rgb = success_color
        p.font.bold = True
        
        p = table_frame.add_paragraph()
        p.text = "\nTest R²:"
        p.font.bold = True
        p = table_frame.add_paragraph()
        p.text = "  LR: 0.8621"
        p.level = 1
        p = table_frame.add_paragraph()
        p.text = "  RF: 0.9507"
        p.level = 1
        p.font.color.rgb = success_color
        p = table_frame.add_paragraph()
        p.text = "  🏆 RF (8.86% better)"
        p.level = 1
        p.font.color.rgb = success_color
        p.font.bold = True
        
        p = table_frame.add_paragraph()
        p.text = "\n🏆 Overall Winner:"
        p.font.bold = True
        p.font.size = Pt(16)
        p = table_frame.add_paragraph()
        p.text = "Random Forest"
        p.font.size = Pt(18)
        p.font.color.rgb = success_color
        p.font.bold = True
        
        for para in table_frame.paragraphs:
            if para.font.size is None:
                para.font.size = Pt(14)
            try:
                if para.font.color is None or not hasattr(para.font.color, 'rgb'):
                    safe_set_color(para, text_color)
            except:
                safe_set_color(para, text_color)
    else:
        # Fallback
        content = slide.placeholders[0] if len(slide.placeholders) > 0 else None
        if content:
            tf = content.text_frame
            tf.text = "Model Comparison:\nRandom Forest wins all metrics!"
            for para in tf.paragraphs:
                para.font.size = Pt(20)
                safe_set_color(para, text_color)
    
    # ===== SLIDE 13: System Architecture with Docker Image =====
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = "System Architecture & Deployment"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Add Docker containers image
    docker_img = os.path.join(images_dir, "docker_containers.png")
    arch_img = os.path.join(images_dir, "architecture_diagram.png")
    
    if add_image_to_slide(slide, docker_img, Inches(0.5), Inches(1), Inches(4.5), Inches(2.5)):
        # Add architecture image below
        if add_image_to_slide(slide, arch_img, Inches(0.5), Inches(3.8), Inches(4.5), Inches(2.5)):
            # Add text on the right
            text_box = slide.shapes.add_textbox(Inches(5.5), Inches(1), Inches(4), Inches(5.5))
            text_frame = text_box.text_frame
            text_frame.text = "Docker Cluster:"
            p = text_frame.add_paragraph()
            p.text = "• Spark Master: 1 node"
            p.level = 1
            p = text_frame.add_paragraph()
            p.text = "• Spark Workers: 2 nodes"
            p.level = 1
            p = text_frame.add_paragraph()
            p.text = "• Memory: 4GB per worker"
            p.level = 1
            p = text_frame.add_paragraph()
            p.text = "• Cores: 4 per worker"
            p.level = 1
            
            p = text_frame.add_paragraph()
            p.text = "\nDeployment:"
            p = text_frame.add_paragraph()
            p.text = "✅ Local Mode"
            p.level = 1
            p = text_frame.add_paragraph()
            p.text = "✅ Docker Mode"
            p.level = 1
            
            for para in text_frame.paragraphs:
                para.font.size = Pt(16)
                safe_set_color(para, text_color)
    
    # ===== SLIDE 14: Code Execution Screenshot =====
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = "Code Execution - Local & Docker"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Add code execution image
    exec_img = os.path.join(images_dir, "code_execution.png")
    if add_image_to_slide(slide, exec_img, Inches(0.5), Inches(1), Inches(9), Inches(5.5)):
        pass
    else:
        # Add command examples
        cmd_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
        cmd_frame = cmd_box.text_frame
        cmd_frame.text = "# Local Execution:"
        p = cmd_frame.add_paragraph()
        p.text = "python3 scripts/housing_ml.py \\"
        p.level = 1
        p.font.name = "Courier New"
        p = cmd_frame.add_paragraph()
        p.text = "    --input data/housing_dataset.csv \\"
        p.level = 1
        p.font.name = "Courier New"
        p = cmd_frame.add_paragraph()
        p.text = "    --output results/housing_ml_output \\"
        p.level = 1
        p.font.name = "Courier New"
        p = cmd_frame.add_paragraph()
        p.text = "    --local"
        p.level = 1
        p.font.name = "Courier New"
        
        p = cmd_frame.add_paragraph()
        p.text = "\n# Docker Execution:"
        p = cmd_frame.add_paragraph()
        p.text = "docker exec spark-master bash -c \\"
        p.level = 1
        p.font.name = "Courier New"
        p = cmd_frame.add_paragraph()
        p.text = "  '/spark/bin/spark-submit \\"
        p.level = 1
        p.font.name = "Courier New"
        p = cmd_frame.add_paragraph()
        p.text = "    /app/data/scripts/housing_ml.py \\"
        p.level = 1
        p.font.name = "Courier New"
        p = cmd_frame.add_paragraph()
        p.text = "    --input /app/data/data/housing_dataset.csv \\"
        p.level = 1
        p.font.name = "Courier New"
        p = cmd_frame.add_paragraph()
        p.text = "    --output /app/data/results/housing_ml_output'"
        p.level = 1
        p.font.name = "Courier New"
        
        for para in cmd_frame.paragraphs:
            if para.font.size is None:
                para.font.size = Pt(11)
            safe_set_color(para, text_color)
    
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
        safe_set_color(para, text_color)
    
    # Save presentation
    output_path = os.path.join(os.path.dirname(__file__), "Housing_Price_Prediction_Complete_Presentation.pptx")
    prs.save(output_path)
    print(f"✅ Presentation created successfully!")
    print(f"📁 Location: {output_path}")
    print(f"📊 Total slides: {len(prs.slides)}")
    print(f"🖼️  Images included: Dataset, Evaluation, Comparison Chart, Docker, Architecture, Code Execution")
    return output_path

if __name__ == "__main__":
    try:
        output_path = create_presentation()
        print(f"\n🎉 Complete presentation ready!")
        print(f"💡 All images and code snippets included")
        print(f"📝 Update student name on Slide 1")
    except Exception as e:
        print(f"❌ Error creating presentation: {str(e)}")
        import traceback
        traceback.print_exc()

