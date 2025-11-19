#!/usr/bin/env python3
"""
Generate PowerPoint presentation for Sales Prediction Project (15 slides)
Includes feature selection, filter/groupby/aggregation examples
Requires: pip install python-pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
import os

def create_presentation():
    """Create PowerPoint presentation for Sales Prediction project (15 slides)."""
    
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
    info_frame.text = "Machine Learning Project\n\nCourse: [Your Course Name]\nStudent: [Your Name]\nDate: November 2024"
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
    p.text = "• Feature Selection: Correlation analysis"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Distributed Computing: Apache Spark"
    p.level = 1
    
    for para in tf.paragraphs:
        para.font.size = Pt(22)
        para.space_after = Pt(10)
    
    # ===== SLIDE 3: Dataset Overview =====
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Dataset Overview"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Table
    table_data = [
        ["Feature", "Type", "Description"],
        ["customer_id", "Integer", "Unique identifier"],
        ["age", "Integer", "Customer age"],
        ["annual_income", "Integer", "Annual income"],
        ["spending_score", "Integer", "Spending score (0-100)"],
        ["purchase_frequency", "Integer", "Purchases per month"],
        ["predicted_revenue", "Double", "Target variable"],
    ]
    
    table = slide.shapes.add_table(len(table_data), len(table_data[0]), 
                                   Inches(0.5), Inches(1.5), Inches(9), Inches(4)).table
    
    for i, row_data in enumerate(table_data):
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
            else:
                cell.fill.fore_color.rgb = RGBColor(255, 255, 255)
                for para in cell.text_frame.paragraphs:
                    para.font.size = Pt(12)
    
    # Stats
    stats_box = slide.shapes.add_textbox(Inches(0.5), Inches(6), Inches(9), Inches(1))
    stats_frame = stats_box.text_frame
    stats_frame.text = "Dataset: 100 records | 12 features + 1 target | Revenue range: $650 - $8,336"
    stats_para = stats_frame.paragraphs[0]
    stats_para.font.size = Pt(16)
    stats_para.font.bold = True
    stats_para.alignment = PP_ALIGN.CENTER
    
    # Image placeholder note
    note_box = slide.shapes.add_textbox(Inches(1), Inches(5.5), Inches(8), Inches(0.4))
    note_frame = note_box.text_frame
    note_frame.text = "📸 Add dataset sample screenshot here"
    note_para = note_frame.paragraphs[0]
    note_para.font.size = Pt(12)
    note_para.font.italic = True
    note_para.font.color.rgb = RGBColor(128, 128, 128)
    
    # ===== SLIDE 4: Methodology =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Methodology"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "ML Pipeline:"
    p = tf.add_paragraph()
    p.text = "1. Data Exploration (EDA with Filter, GroupBy, Aggregation)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "2. Data Preprocessing (Cleaning, Type casting)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "3. Feature Selection (Correlation analysis)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "4. Feature Engineering (Categorical encoding)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "5. Model Training (Linear Regression)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "6. Model Evaluation (Multiple metrics)"
    p.level = 1
    
    for para in tf.paragraphs:
        para.font.size = Pt(20)
        para.space_after = Pt(8)
    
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
    p.text = "• Select features with correlation >= threshold (0.1)"
    p.level = 1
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
        para.font.size = Pt(22)
        para.space_after = Pt(10)
    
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
    p.text = "   Uses features from feature selection step"
    p.level = 2
    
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
    p.text = "Features: Selected via correlation analysis"
    p
    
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
    
    code_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(9), Inches(5.5))
    code_frame = code_box.text_frame
    code_frame.word_wrap = True
    code_text = """# 1. Load Data
data = spark.read.csv("customer_sales_data.csv")

# 2. Explore Data (Filter, GroupBy, Aggregation)
data = explore_data(spark, data)

# 3. Preprocess Data
data = preprocess_data(data)

# 4. Feature Selection
selected_features = perform_feature_selection(spark, data)

# 5. Create Features
final_data = create_features(data, selected_features)

# 6. Train Model
model = LinearRegression().fit(train_data)

# 7. Evaluate Model
predictions = model.transform(test_data)
metrics = evaluate_model(predictions)"""
    
    code_frame.text = code_text
    for para in code_frame.paragraphs:
        para.font.name = "Courier New"
        para.font.size = Pt(14)
        para.space_after = Pt(4)
    
    code_box.fill.solid()
    code_box.fill.fore_color.rgb = RGBColor(245, 245, 245)
    code_box.line.color.rgb = RGBColor(200, 200, 200)
    code_box.line.width = Pt(1)
    
    # Image placeholder
    note_box = slide.shapes.add_textbox(Inches(1), Inches(6.5), Inches(8), Inches(0.5))
    note_frame = note_box.text_frame
    note_frame.text = "📸 Add code execution screenshot here"
    note_para = note_frame.paragraphs[0]
    note_para.font.size = Pt(12)
    note_para.font.italic = True
    note_para.font.color.rgb = RGBColor(128, 128, 128)
    
    # ===== SLIDE 10: Results - Model Performance =====
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Results: Model Performance"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Results table
    results_data = [
        ["Metric", "Value", "Interpretation"],
        ["RMSE", "421.28", "Average prediction error"],
        ["MAE", "339.75", "Mean absolute error"],
        ["R²", "0.9513", "95.13% variance explained"],
        ["MPE", "21.22%", "Mean percentage error"],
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
            elif i == 3:
                cell.fill.fore_color.rgb = RGBColor(255, 242, 204)
                for para in cell.text_frame.paragraphs:
                    para.font.bold = True
                    para.font.size = Pt(16)
                    if j == 1:
                        para.font.color.rgb = success_color
            else:
                cell.fill.fore_color.rgb = RGBColor(255, 255, 255)
                for para in cell.text_frame.paragraphs:
                    para.font.size = Pt(14)
    
    # Interpretation
    interp_box = slide.shapes.add_textbox(Inches(1), Inches(4.5), Inches(8), Inches(2))
    interp_frame = interp_box.text_frame
    interp_frame.text = "Model Interpretation:"
    p = interp_frame.add_paragraph()
    p.text = "✅ Excellent Model Fit (R² = 0.95)"
    p.font.bold = True
    p.font.size = Pt(20)
    p.font.color.rgb = success_color
    p = interp_frame.add_paragraph()
    p.text = "• Model explains 95.13% of revenue variance"
    p = interp_frame.add_paragraph()
    p.text = "• Highly accurate predictions"
    
    for para in interp_frame.paragraphs[1:]:
        para.font.size = Pt(16)
        para.space_after = Pt(6)
    
    # Image placeholder
    note_box = slide.shapes.add_textbox(Inches(1), Inches(6.5), Inches(8), Inches(0.5))
    note_frame = note_box.text_frame
    note_frame.text = "📸 Add results visualization/chart here"
    note_para = note_frame.paragraphs[0]
    note_para.font.size = Pt(12)
    note_para.font.italic = True
    note_para.font.color.rgb = RGBColor(128, 128, 128)
    
    # ===== SLIDE 11: Sample Predictions =====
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
        ["Customer ID", "Actual Revenue", "Predicted Revenue", "Error %"],
        ["4", "$4,803.75", "$4,607.40", "4.1%"],
        ["37", "$3,255.00", "$4,029.86", "23.8%"],
        ["80", "$1,930.50", "$2,147.77", "11.3%"],
        ["41", "$1,380.00", "$1,387.09", "0.5%"],
        ["13", "$4,412.25", "$4,602.24", "4.3%"],
    ]
    
    table = slide.shapes.add_table(len(pred_data), len(pred_data[0]), 
                                   Inches(0.5), Inches(1.3), Inches(9), Inches(3)).table
    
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
    
    # Summary
    summary_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.8), Inches(9), Inches(1.5))
    summary_frame = summary_box.text_frame
    summary_frame.text = "Summary:"
    p = summary_frame.add_paragraph()
    p.text = "• Average Error: 21.22%"
    p = summary_frame.add_paragraph()
    p.text = "• Most predictions within 20% of actual values"
    p = summary_frame.add_paragraph()
    p.text = "• Predictions generated for all 100 customers"
    
    for para in summary_frame.paragraphs:
        para.font.size = Pt(18)
        para.space_after = Pt(8)
    
    # Image placeholder
    note_box = slide.shapes.add_textbox(Inches(1), Inches(6.5), Inches(8), Inches(0.5))
    note_frame = note_box.text_frame
    note_frame.text = "📸 Add predictions table screenshot here"
    note_para = note_frame.paragraphs[0]
    note_para.font.size = Pt(12)
    note_para.font.italic = True
    note_para.font.color.rgb = RGBColor(128, 128, 128)
    
    # ===== SLIDE 12: Architecture =====
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "System Architecture"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Architecture text
    arch_box = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(4))
    arch_frame = arch_box.text_frame
    arch_frame.text = """Data Source (CSV)
         ↓
Spark Cluster (Master + 2 Workers)
         ↓
Data Exploration (Filter, GroupBy, Aggregation)
         ↓
Feature Selection (Correlation Analysis)
         ↓
Feature Engineering (Encoding, Assembly)
         ↓
Model Training (Linear Regression)
         ↓
Model Evaluation & Predictions
         ↓
Output Files (Model, Predictions, Metrics)"""
    
    for para in arch_frame.paragraphs:
        para.font.name = "Courier New"
        para.font.size = Pt(16)
        para.space_after = Pt(4)
    
    # Image placeholder
    note_box = slide.shapes.add_textbox(Inches(1), Inches(6), Inches(8), Inches(1))
    note_frame = note_box.text_frame
    note_frame.text = "📸 Add architecture diagram image here (use draw.io or PowerPoint shapes)"
    note_para = note_frame.paragraphs[0]
    note_para.font.size = Pt(14)
    note_para.font.italic = True
    note_para.font.color.rgb = RGBColor(128, 128, 128)
    
    # ===== SLIDE 13: Deployment =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Deployment & Output"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Deployment Options:"
    p = tf.add_paragraph()
    p.text = "Local: python3 test_sales_prediction_local.py"
    p.level = 1
    p.font.name = "Courier New"
    p.font.size = Pt(14)
    p = tf.add_paragraph()
    p.text = "Container: docker-compose up -d && ./test_sales_prediction_container.sh"
    p.level = 1
    p.font.name = "Courier New"
    p.font.size = Pt(14)
    p = tf.add_paragraph()
    p.text = "Output Files:"
    p = tf.add_paragraph()
    p.text = "• Trained Model (MLlib format)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Predictions (CSV & Parquet)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Evaluation Summary"
    p.level = 1
    
    for para in tf.paragraphs:
        if para.font.name != "Courier New":
            para.font.size = Pt(20)
        para.space_after = Pt(8)
    
    # Image placeholder
    note_box = slide.shapes.add_textbox(Inches(1), Inches(6), Inches(8), Inches(1))
    note_frame = note_box.text_frame
    note_frame.text = "📸 Add Docker containers screenshot and output files structure here"
    note_para = note_frame.paragraphs[0]
    note_para.font.size = Pt(14)
    note_para.font.italic = True
    note_para.font.color.rgb = RGBColor(128, 128, 128)
    
    # ===== SLIDE 14: Key Achievements =====
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Key Achievements"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Technical:"
    p = tf.add_paragraph()
    p.text = "✅ Feature Selection: Correlation analysis implemented"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Data Operations: Filter, GroupBy, Aggregation demonstrated"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Excellent Model Performance: R² = 0.95"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Distributed Computing: Apache Spark cluster"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Production-Ready: Model persistence & predictions"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Business Value:"
    p = tf.add_paragraph()
    p.text = "• Accurate revenue forecasting"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Better customer segmentation"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Optimized marketing strategies"
    p.level = 1
    
    for para in tf.paragraphs:
        para.font.size = Pt(20)
        para.space_after = Pt(8)
    
    # ===== SLIDE 15: Conclusion & Questions =====
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(240, 240, 240)
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "Conclusion"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(48)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    title_para.alignment = PP_ALIGN.CENTER
    
    content_box = slide.shapes.add_textbox(Inches(1), Inches(3.2), Inches(8), Inches(2))
    content_frame = content_box.text_frame
    content_frame.text = "✅ Successfully implemented Linear Regression with Feature Selection\n✅ Achieved excellent performance (R² = 0.95)\n✅ Demonstrated Filter, GroupBy, and Aggregation operations\n✅ Built scalable system using Apache Spark\n✅ Production-ready with model persistence"
    
    for para in content_frame.paragraphs:
        para.font.size = Pt(20)
        para.space_after = Pt(10)
        para.alignment = PP_ALIGN.CENTER
    
    qa_box = slide.shapes.add_textbox(Inches(1), Inches(5.5), Inches(8), Inches(1))
    qa_frame = qa_box.text_frame
    qa_frame.text = "Questions & Discussion"
    qa_para = qa_frame.paragraphs[0]
    qa_para.font.size = Pt(32)
    qa_para.font.bold = True
    qa_para.font.color.rgb = subtitle_color
    qa_para.alignment = PP_ALIGN.CENTER
    
    contact_box = slide.shapes.add_textbox(Inches(1), Inches(6.5), Inches(8), Inches(0.8))
    contact_frame = contact_box.text_frame
    contact_frame.text = "Contact: [Your Email] | Repository: [GitHub Link]"
    contact_para = contact_frame.paragraphs[0]
    contact_para.font.size = Pt(16)
    contact_para.font.color.rgb = text_color
    contact_para.alignment = PP_ALIGN.CENTER
    
    return prs


def main():
    """Generate PowerPoint presentation."""
    print("Creating PowerPoint presentation (15 slides)...")
    
    try:
        prs = create_presentation()
        output_file = "Sales_Prediction_Presentation_v2.pptx"
        prs.save(output_file)
        print(f"✅ Presentation created successfully: {output_file}")
        print(f"\n📝 Slides included:")
        print("   1. Title Slide")
        print("   2. Problem Statement")
        print("   3. Dataset Overview")
        print("   4. Methodology")
        print("   5. Feature Selection")
        print("   6. Data Operations (Filter, GroupBy, Aggregation)")
        print("   7. Feature Engineering")
        print("   8. Model Architecture")
        print("   9. Implementation")
        print("   10. Results - Model Performance")
        print("   11. Sample Predictions")
        print("   12. System Architecture")
        print("   13. Deployment & Output")
        print("   14. Key Achievements")
        print("   15. Conclusion & Questions")
        print(f"\n📸 Image placeholders added. Add screenshots to slides:")
        print("   - Slide 3: Dataset sample screenshot")
        print("   - Slide 9: Code execution screenshot")
        print("   - Slide 10: Results visualization")
        print("   - Slide 11: Predictions table screenshot")
        print("   - Slide 12: Architecture diagram")
        print("   - Slide 13: Docker containers & output files")
    except ImportError:
        print("❌ Error: python-pptx not installed")
        print("   Please install it using: pip install python-pptx")
    except Exception as e:
        print(f"❌ Error creating presentation: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

