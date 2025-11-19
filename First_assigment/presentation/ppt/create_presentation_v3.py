#!/usr/bin/env python3
"""
Generate PowerPoint presentation for Sales Prediction Project (15 slides)
Updated with latest metrics: R² = 0.9672, RMSE = 312.70, etc.
Includes image placeholders and actual data from evaluation summary
Requires: pip install python-pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
import os

def create_presentation():
    """Create PowerPoint presentation for Sales Prediction project (15 slides) with updated metrics."""
    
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
    
    # ===== SLIDE 1: Title Slide =====
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(240, 240, 240)
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.text = "Sales Prediction using Linear Regression"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(44)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    title_para.alignment = PP_ALIGN.CENTER
    
    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(3.5), Inches(8), Inches(0.8))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "Apache Spark MLlib & PySpark\nWith Feature Selection & Data Operations"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = Pt(24)
    subtitle_para.font.color.rgb = subtitle_color
    subtitle_para.alignment = PP_ALIGN.CENTER
    
    info_box = slide.shapes.add_textbox(Inches(1), Inches(5), Inches(8), Inches(2))
    info_frame = info_box.text_frame
    info_frame.text = "Machine Learning Project\n\nCourse: Big Data Analytics\nStudent: [Your Name]\nDate: November 2024"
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
    p.text = "• Predict customer revenue to optimize marketing strategies"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Forecast sales for better inventory management"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Identify high-value customers"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Solution:"
    p = tf.add_paragraph()
    p.text = "• Machine Learning: Linear Regression with PySpark MLlib"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Feature Selection: Correlation analysis (threshold: 0.05)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Data Operations: Filter, GroupBy, Aggregation"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Distributed Computing: Apache Spark Cluster"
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
    p.text = "• Total Records: 100 customers"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "• Features: 12 input + 1 target"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "• Numeric Features: 9"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "  - age, annual_income, spending_score"
    p.level = 2
    p = info_frame.add_paragraph()
    p.text = "  - purchase_frequency, avg_order_value"
    p.level = 2
    p = info_frame.add_paragraph()
    p.text = "  - membership_years, promotion_usage"
    p.level = 2
    p = info_frame.add_paragraph()
    p.text = "  - website_visits, last_purchase_days"
    p.level = 2
    p = info_frame.add_paragraph()
    p.text = "• Categorical Features: 2"
    p.level = 1
    p = info_frame.add_paragraph()
    p.text = "  - product_category, region"
    p.level = 2
    p = info_frame.add_paragraph()
    p.text = "• Target Variable: predicted_revenue"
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
    img_note_frame.text = "📸 Dataset Sample\n\nAdd screenshot of dataset CSV file\nor sample data here"
    img_note_para = img_note_frame.paragraphs[0]
    img_note_para.font.size = Pt(14)
    img_note_para.font.italic = True
    img_note_para.font.color.rgb = RGBColor(128, 128, 128)
    img_note_para.alignment = PP_ALIGN.CENTER
    
    # Sample data table
    sample_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.5), Inches(9), Inches(2.5))
    sample_frame = sample_box.text_frame
    sample_frame.text = "Sample Data:"
    p = sample_frame.add_paragraph()
    p.text = "Customer ID | Age | Income | Revenue"
    p.font.name = "Courier New"
    p.font.size = Pt(12)
    p = sample_frame.add_paragraph()
    p.text = "1           | 25  | 15000  | 1252.50"
    p.font.name = "Courier New"
    p.font.size = Pt(12)
    p = sample_frame.add_paragraph()
    p.text = "2           | 35  | 35000  | 2169.00"
    p.font.name = "Courier New"
    p.font.size = Pt(12)
    p = sample_frame.add_paragraph()
    p.text = "4           | 30  | 59000  | 4803.75"
    p.font.name = "Courier New"
    p.font.size = Pt(12)
    
    # ===== SLIDE 4: Methodology =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Methodology"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "ML Pipeline Stages:"
    p = tf.add_paragraph()
    p.text = "1. Data Exploration: Filter, GroupBy, Aggregation"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "2. Data Preprocessing: Cleaning and type casting"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "3. Feature Selection: Correlation analysis (threshold: 0.05)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "4. Feature Engineering: Categorical encoding and assembly"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "5. Model Training: Linear Regression with hyperparameters"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "6. Model Evaluation: Multiple metrics (RMSE, MAE, R², MPE)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "7. Results Export: Model, predictions, and reports"
    p.level = 1
    
    for para in tf.paragraphs:
        para.font.size = Pt(20)
        para.space_after = Pt(6)
    
    # ===== SLIDE 5: Feature Selection =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Feature Selection"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Correlation Analysis:"
    p = tf.add_paragraph()
    p.text = "• Calculate correlation between each feature and target"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Select features with correlation >= threshold (0.05)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Safety check: Use all features if < 5 selected"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Results:"
    p = tf.add_paragraph()
    p.text = "• Selected: 9 numeric features (all features)"
    p.level = 1
    p.font.bold = True
    p.font.color.rgb = success_color
    p = tf.add_paragraph()
    p.text = "  - membership_years, promotion_usage, avg_order_value"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "  - website_visits, age, purchase_frequency"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "  - annual_income, spending_score, last_purchase_days"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "Benefits:"
    p = tf.add_paragraph()
    p.text = "• Reduces model complexity"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Improves training speed"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Focuses on relevant features"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Better model performance"
    p.level = 1
    
    for para in tf.paragraphs:
        para.font.size = Pt(18)
        para.space_after = Pt(6)
    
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
    code_text = """FILTER Example:
high_revenue = data.filter(col("predicted_revenue") > 3000)
high_income = data.filter(col("annual_income") > 50000)

GROUPBY Example:
revenue_by_category = data.groupBy("product_category").agg(
    avg("predicted_revenue").alias("avg_revenue"),
    count("customer_id").alias("customer_count")
)

AGGREGATION Example:
revenue_stats = data.agg(
    mean("predicted_revenue").alias("mean_revenue"),
    stddev("predicted_revenue").alias("stddev_revenue"),
    min("predicted_revenue").alias("min_revenue"),
    max("predicted_revenue").alias("max_revenue")
)"""
    
    code_frame.text = code_text
    for para in code_frame.paragraphs:
        para.font.name = "Courier New"
        para.font.size = Pt(14)
        para.space_after = Pt(6)
    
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
    tf.text = "Steps:"
    p = tf.add_paragraph()
    p.text = "1. String Indexing: Convert categorical to numeric"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   Example: 'Electronics' → 0, 'Clothing' → 1"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "2. One-Hot Encoding: Create binary columns"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   Prevents ordinal bias"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "3. Feature Assembly: Combine selected features"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   Uses 9 numeric features + 2 encoded categorical features"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "   Total: 11 features in final model"
    p.level = 2
    p.font.bold = True
    p.font.color.rgb = success_color
    
    for para in tf.paragraphs:
        para.font.size = Pt(20)
        para.space_after = Pt(8)
    
    # ===== SLIDE 8: Model Architecture =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Model Architecture"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Linear Regression:"
    p = tf.add_paragraph()
    p.text = "Formula: Revenue = β₀ + β₁×Feature₁ + ... + βₙ×Featureₙ"
    p.level = 1
    p.font.name = "Courier New"
    p.font.size = Pt(16)
    p = tf.add_paragraph()
    p.text = "Hyperparameters:"
    p = tf.add_paragraph()
    p.text = "• Max Iterations: 100"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Regularization (L2): 0.3"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Elastic Net: 0.8"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Train/Test Split: 80/20 (83 training, 17 test)"
    p = tf.add_paragraph()
    p.text = "Features Used: 11 features (9 numeric + 2 categorical)"
    p.font.bold = True
    p.font.color.rgb = success_color
    p = tf.add_paragraph()
    p.text = "Intercept: -4826.90"
    
    for para in tf.paragraphs:
        if para.font.name != "Courier New":
            para.font.size = Pt(20)
        para.space_after = Pt(8)
    
    # ===== SLIDE 9: Implementation =====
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
    code_text = """# 1. Load Data
data = spark.read.csv("customer_sales_data.csv")

# 2. Explore Data
# Filter, GroupBy, Aggregation
data = explore_data(spark, data)

# 3. Preprocess Data
data = preprocess_data(data)

# 4. Feature Selection
selected_features = perform_feature_selection(
    spark, data, 
    correlation_threshold=0.05
)

# 5. Create Features
final_data = create_features(
    data, selected_features
)

# 6. Train Model
model = LinearRegression().fit(train_data)

# 7. Evaluate Model
predictions = model.transform(test_data)
metrics = evaluate_model(predictions)"""
    
    code_frame.text = code_text
    for para in code_frame.paragraphs:
        para.font.name = "Courier New"
        para.font.size = Pt(12)
        para.space_after = Pt(4)
    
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
    img_note_frame.text = "📸 Code Execution Screenshot\n\nAdd screenshot of:\n• Terminal running script\n• Feature selection output\n• Model training output"
    img_note_para = img_note_frame.paragraphs[0]
    img_note_para.font.size = Pt(14)
    img_note_para.font.italic = True
    img_note_para.font.color.rgb = RGBColor(128, 128, 128)
    img_note_para.alignment = PP_ALIGN.CENTER
    
    # ===== SLIDE 10: Results - Model Performance =====
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Results: Model Performance"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Results table (UPDATED WITH NEW METRICS)
    results_data = [
        ["Metric", "Value", "Interpretation"],
        ["RMSE", "312.70", "Low prediction error"],
        ["MAE", "252.57", "Accurate predictions"],
        ["R²", "0.9672", "96.72% variance explained"],
        ["MPE", "12.58%", "Mean percentage error"],
    ]
    
    table = slide.shapes.add_table(len(results_data), len(results_data[0]), 
                                   Inches(1), Inches(1.5), Inches(8), Inches(2.5)).table
    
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
                    para.font.size = Pt(16)
            elif i == 3:  # R² row
                cell.fill.fore_color.rgb = RGBColor(255, 242, 204)
                for para in cell.text_frame.paragraphs:
                    para.font.bold = True
                    para.font.size = Pt(18)
                    if j == 1:
                        para.font.color.rgb = success_color
            else:
                cell.fill.fore_color.rgb = RGBColor(255, 255, 255)
                for para in cell.text_frame.paragraphs:
                    para.font.size = Pt(14)
    
    # Interpretation (UPDATED)
    interp_box = slide.shapes.add_textbox(Inches(1), Inches(4.5), Inches(4), Inches(2))
    interp_frame = interp_box.text_frame
    interp_frame.text = "Model Interpretation:"
    p = interp_frame.add_paragraph()
    p.text = "✅ Excellent Model Fit"
    p.font.bold = True
    p.font.size = Pt(22)
    p.font.color.rgb = success_color
    p = interp_frame.add_paragraph()
    p.text = "• R² = 0.9672 (96.72%)"
    p.font.bold = True
    p.font.size = Pt(18)
    p = interp_frame.add_paragraph()
    p.text = "• Model explains 96.72% of revenue variance"
    p.font.size = Pt(16)
    p = interp_frame.add_paragraph()
    p.text = "• Highly accurate predictions"
    p.font.size = Pt(16)
    p = interp_frame.add_paragraph()
    p.text = "• Low error rate (RMSE = 312.70)"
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
    img_note_frame.text = "📸 Results Visualization\n\nAdd chart showing:\n• R² score (0.9672)\n• RMSE, MAE metrics\n• Model performance comparison"
    img_note_para = img_note_frame.paragraphs[0]
    img_note_para.font.size = Pt(12)
    img_note_para.font.italic = True
    img_note_para.font.color.rgb = RGBColor(128, 128, 128)
    img_note_para.alignment = PP_ALIGN.CENTER
    
    # ===== SLIDE 11: Sample Predictions =====
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Results: Sample Predictions"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Predictions table (UPDATED WITH ACTUAL DATA)
    pred_data = [
        ["Customer ID", "Actual Revenue", "Predicted Revenue", "Error %"],
        ["1", "$1,252.50", "$1,729.09", "38.1%"],
        ["2", "$2,169.00", "$2,746.88", "26.6%"],
        ["4", "$4,803.75", "$4,605.08", "4.1%"],
        ["6", "$5,205.00", "$5,300.75", "1.8%"],
        ["9", "$8,130.50", "$7,739.61", "4.8%"],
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
                    para.font.size = Pt(12)
            else:
                cell.fill.fore_color.rgb = RGBColor(255, 255, 255)
                for para in cell.text_frame.paragraphs:
                    para.font.size = Pt(11)
    
    # Summary (UPDATED)
    summary_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(4.5), Inches(1.5))
    summary_frame = summary_box.text_frame
    summary_frame.text = "Summary:"
    p = summary_frame.add_paragraph()
    p.text = "• Mean Percentage Error: 12.58%"
    p.font.bold = True
    p = summary_frame.add_paragraph()
    p.text = "• Predictions generated for all 100 customers"
    p = summary_frame.add_paragraph()
    p.text = "• Most predictions within 15% of actual values"
    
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
    img_note_frame.text = "📸 Predictions Table Screenshot\n\nAdd screenshot of:\n• predictions_all_csv file\n• Excel/viewer showing predictions\n• Actual vs Predicted comparison"
    img_note_para = img_note_frame.paragraphs[0]
    img_note_para.font.size = Pt(12)
    img_note_para.font.italic = True
    img_note_para.font.color.rgb = RGBColor(128, 128, 128)
    img_note_para.alignment = PP_ALIGN.CENTER
    
    # ===== SLIDE 12: System Architecture =====
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "System Architecture"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Architecture diagram placeholder
    arch_placeholder = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1), Inches(1.3), Inches(8), Inches(5))
    arch_placeholder.fill.solid()
    arch_placeholder.fill.fore_color.rgb = RGBColor(245, 245, 245)
    arch_placeholder.line.color.rgb = RGBColor(200, 200, 200)
    arch_placeholder.line.width = Pt(2)
    
    arch_note = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(2.5))
    arch_note_frame = arch_note.text_frame
    arch_note_frame.text = "📸 Architecture Diagram\n\nCreate diagram showing:\n\nData Source (CSV)\n    ↓\nSpark Cluster (Master + 2 Workers)\n    ↓\nData Exploration (Filter, GroupBy, Aggregation)\n    ↓\nFeature Selection (Correlation Analysis)\n    ↓\nFeature Engineering (Encoding, Assembly)\n    ↓\nModel Training (Linear Regression)\n    ↓\nModel Evaluation & Predictions\n    ↓\nOutput Files (Model, Predictions, Metrics)\n\nUse draw.io, PowerPoint shapes, or Lucidchart"
    arch_note_para = arch_note_frame.paragraphs[0]
    arch_note_para.font.size = Pt(14)
    arch_note_para.font.italic = True
    arch_note_para.font.color.rgb = RGBColor(128, 128, 128)
    arch_note_para.alignment = PP_ALIGN.CENTER
    
    # ===== SLIDE 13: Deployment & Output =====
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Deployment & Output"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Deployment info (left side)
    deploy_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(4.5), Inches(2.5))
    deploy_frame = deploy_box.text_frame
    deploy_frame.text = "Deployment Methods:"
    p = deploy_frame.add_paragraph()
    p.text = "• Local Execution: Python script"
    p.level = 1
    p = deploy_frame.add_paragraph()
    p.text = "• Container Execution: Docker Compose"
    p.level = 1
    p = deploy_frame.add_paragraph()
    p.text = "• Spark Cluster: Master + 2 Workers"
    p.level = 1
    p = deploy_frame.add_paragraph()
    p.text = "Output Files:"
    p = deploy_frame.add_paragraph()
    p.text = "• Model: linear_regression_model/"
    p.level = 1
    p = deploy_frame.add_paragraph()
    p.text = "• Predictions: predictions_all_csv/ (100 records)"
    p.level = 1
    p = deploy_frame.add_paragraph()
    p.text = "• Evaluation: evaluation_summary.txt"
    p.level = 1
    
    for para in deploy_frame.paragraphs:
        para.font.size = Pt(16)
        para.space_after = Pt(4)
    
    # Image placeholder for Docker/output (right side)
    img_placeholder = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.5), Inches(1.3), Inches(4), Inches(5))
    img_placeholder.fill.solid()
    img_placeholder.fill.fore_color.rgb = RGBColor(245, 245, 245)
    img_placeholder.line.color.rgb = RGBColor(200, 200, 200)
    img_placeholder.line.width = Pt(2)
    
    img_note = slide.shapes.add_textbox(Inches(5.5), Inches(2.5), Inches(4), Inches(2.5))
    img_note_frame = img_note.text_frame
    img_note_frame.text = "📸 Docker Containers & Output Files\n\nAdd screenshots of:\n• docker ps (running containers)\n• Output directory structure\n• Evaluation summary file\n• Predictions CSV files"
    img_note_para = img_note_frame.paragraphs[0]
    img_note_para.font.size = Pt(14)
    img_note_para.font.italic = True
    img_note_para.font.color.rgb = RGBColor(128, 128, 128)
    img_note_para.alignment = PP_ALIGN.CENTER
    
    # ===== SLIDE 14: Key Achievements =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Key Achievements"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Technical Achievements:"
    p = tf.add_paragraph()
    p.text = "• Excellent Model Performance: R² = 0.9672 (96.72%)"
    p.level = 1
    p.font.bold = True
    p.font.color.rgb = success_color
    p = tf.add_paragraph()
    p.text = "• Feature Selection: Correlation analysis implemented"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Data Operations: Filter, GroupBy, Aggregation demonstrated"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Distributed Computing: Apache Spark cluster"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Production-Ready: Model saved and predictions exported"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Business Value:"
    p = tf.add_paragraph()
    p.text = "• Accurate Predictions: 96.72% variance explained"
    p.level = 1
    p.font.bold = True
    p = tf.add_paragraph()
    p.text = "• Low Error Rate: RMSE = 312.70, MAE = 252.57"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Scalable: Handles large datasets with Spark"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Deployable: Model ready for production use"
    p.level = 1
    
    for para in tf.paragraphs:
        para.font.size = Pt(20)
        para.space_after = Pt(6)
    
    # ===== SLIDE 15: Conclusion & Questions =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Conclusion & Questions"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Summary:"
    p = tf.add_paragraph()
    p.text = "• Successfully implemented Sales Prediction using Linear Regression"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Excellent model performance: R² = 0.9672 (96.72%)"
    p.level = 1
    p.font.bold = True
    p.font.color.rgb = success_color
    p = tf.add_paragraph()
    p.text = "• Feature selection and data operations demonstrated"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Production-ready model with predictions for all customers"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Future Work:"
    p = tf.add_paragraph()
    p.text = "• Hyperparameter tuning for further optimization"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Feature engineering improvements"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Real-time prediction deployment"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Thank You!"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = title_color
    p = tf.add_paragraph()
    p.text = "Questions?"
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = accent_color
    
    for para in tf.paragraphs:
        if para.font.size != Pt(28) and para.font.size != Pt(24):
            para.font.size = Pt(20)
        para.space_after = Pt(8)
    
    return prs

def add_images_to_presentation(prs, image_dir="presentation_screenshots"):
    """Add images to presentation slides if available."""
    
    # Check if image directory exists
    if not os.path.exists(image_dir):
        print(f"⚠️  Image directory '{image_dir}' not found. Skipping image addition.")
        return prs
    
    # List of image files to add (if they exist as PNG/JPG)
    image_files = {
        3: "dataset_sample.png",  # Slide 3
        9: "code_execution.png",  # Slide 9
        10: "results_chart.png",  # Slide 10
        11: "predictions_table.png",  # Slide 11
        12: "architecture_diagram.png",  # Slide 12
        13: "docker_output.png",  # Slide 13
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
                        # Remove placeholder
                        sp = shape._element
                        sp.getparent().remove(sp)
                        # Add image
                        slide.shapes.add_picture(img_path, Inches(5.5), Inches(1.3), Inches(4), Inches(3))
                        print(f"✅ Added image to slide {slide_num}: {img_file}")
            except Exception as e:
                print(f"⚠️  Could not add image to slide {slide_num}: {e}")
        else:
            print(f"ℹ️  Image not found for slide {slide_num}: {img_file} (will use placeholder)")
    
    return prs

if __name__ == "__main__":
    print("=" * 80)
    print("GENERATING POWERPOINT PRESENTATION")
    print("=" * 80)
    
    # Create presentation
    print("\n[1] Creating presentation structure...")
    prs = create_presentation()
    print("   ✅ Presentation structure created")
    
    # Try to add images
    print("\n[2] Adding images (if available)...")
    prs = add_images_to_presentation(prs)
    print("   ✅ Image placeholders added")
    
    # Save presentation
    output_file = "Sales_Prediction_Presentation_v3.pptx"
    print(f"\n[3] Saving presentation to: {output_file}")
    prs.save(output_file)
    print("   ✅ Presentation saved!")
    
    print("\n" + "=" * 80)
    print("PRESENTATION GENERATED SUCCESSFULLY!")
    print("=" * 80)
    print(f"\n📊 File: {output_file}")
    print(f"📏 Slides: 15")
    print(f"✅ Status: Ready (images need to be added manually)")
    print("\n📸 Next Steps:")
    print("   1. Open the presentation in PowerPoint")
    print("   2. Follow PRESENTATION_IMAGES_GUIDE.md")
    print("   3. Add screenshots to slides with 📸 placeholders")
    print("   4. Remove placeholder text after adding images")
    print("\n" + "=" * 80)

